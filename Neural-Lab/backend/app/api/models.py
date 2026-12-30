import json
from pathlib import Path

from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.services.model_export import export_trained_model, import_trained_model
from app.services.model_persistence import (
    save_model_section, load_model_section,
    save_data_section, load_data_section,
    save_weights_section, load_weights_section,
    list_model_packages, save_complete_package,
)

router = APIRouter(prefix="/models", tags=["Models"])
MAX_FILE_SIZE = 100 * 1024 * 1024


class ModelSectionRequest(BaseModel):
    config: dict
    overwrite: bool = False


class CompletePackageRequest(BaseModel):
    config: dict
    job_id: str
    overwrite: bool = False


class WeightsSectionRequest(BaseModel):
    config: dict
    job_id: str
    overwrite: bool = False


def handle_error(exc):
    if isinstance(exc, FileNotFoundError):
        raise HTTPException(404, str(exc))
    if isinstance(exc, KeyError):
        raise HTTPException(404, str(exc))
    if isinstance(exc, FileExistsError):
        raise HTTPException(409, str(exc))
    if isinstance(exc, ValueError):
        raise HTTPException(422, str(exc))
    raise HTTPException(500, "Package operation failed")


@router.get("/packages")
def list_packages():
    try:
        return list_model_packages()
    except Exception as exc:
        handle_error(exc)


@router.post("/packages/{name}/complete/save")
def save_complete(name: str, request: CompletePackageRequest):
    try:
        return save_complete_package(name, request.config, request.job_id, request.overwrite)
    except Exception as exc:
        handle_error(exc)


@router.post("/packages/{name}/model/save")
def save_model(name: str, request: ModelSectionRequest):
    try:
        return save_model_section(name, request.config, request.overwrite)
    except Exception as exc:
        handle_error(exc)


@router.get("/packages/{name}/model/load")
def load_model(name: str):
    try:
        return load_model_section(name)
    except Exception as exc:
        handle_error(exc)


@router.post("/packages/{name}/data/save")
async def save_data(
    name: str,
    file: UploadFile = File(...),
    selection: str = Form("{}"),
    overwrite: bool = Form(False),
):
    try:
        content = await file.read(MAX_FILE_SIZE + 1)
        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(413, "Maximum dataset size is 100 MB")
        return save_data_section(
            name, file.filename or "", content, json.loads(selection), overwrite
        )
    except HTTPException:
        raise
    except Exception as exc:
        handle_error(exc)
    finally:
        await file.close()


@router.get("/packages/{name}/data/load")
def load_data(name: str):
    try:
        path, metadata = load_data_section(name)
        return StreamingResponse(
            path.open("rb"),
            media_type="application/octet-stream",
            headers={
                "Content-Disposition": f'attachment; filename="{path.name}"',
                "X-Dataset-Metadata": json.dumps(metadata, ensure_ascii=False),
            },
        )
    except Exception as exc:
        handle_error(exc)


@router.post("/packages/{name}/weights/save")
def save_weights(name: str, request: WeightsSectionRequest):
    try:
        return save_weights_section(
            name, request.config, request.job_id, request.overwrite
        )
    except Exception as exc:
        handle_error(exc)


@router.get("/packages/{name}/weights/load")
def load_weights(name: str):
    try:
        return load_weights_section(name)
    except Exception as exc:
        handle_error(exc)


@router.get("/{job_id}/export")
def export_model(job_id: str):
    try:
        buffer = export_trained_model(job_id)
        return StreamingResponse(
            buffer,
            media_type="application/vnd.pytorch",
            headers={"Content-Disposition": f'attachment; filename="neural-lab-{job_id}.pt"'},
        )
    except KeyError as exc:
        raise HTTPException(404, str(exc))
    except ValueError as exc:
        raise HTTPException(409, str(exc))
    except Exception:
        raise HTTPException(500, "Model export failed")


@router.post("/import")
async def import_model(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pt"):
        raise HTTPException(400, "Only .pt files are accepted")
    try:
        content = await file.read(MAX_FILE_SIZE + 1)
        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(413, "Model file exceeds 100 MB")
        return import_trained_model(content)
    except HTTPException:
        raise
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    except Exception:
        raise HTTPException(500, "Model import failed")
    finally:
        await file.close()

@router.get("/packages/{name}/complete/load")
def get_complete_package(name: str):
    from app.services.package_loader import load_complete_package

    try:
        return load_complete_package(name)
    except FileNotFoundError as exc:
        raise HTTPException(404, str(exc))
    except KeyError as exc:
        raise HTTPException(404, str(exc))
    except ValueError as exc:
        raise HTTPException(422, str(exc))
    except Exception:
        raise HTTPException(500, "Complete package loading failed")

