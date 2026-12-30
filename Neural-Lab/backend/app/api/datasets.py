import json

from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from app.services.dataset_loader import load_dataset
from app.services.dataset_preparer import prepare_dataset

router = APIRouter(prefix="/datasets", tags=["Datasets"])

MAX_FILE_SIZE = 100 * 1024 * 1024


async def read_upload(file: UploadFile):
    filename = file.filename or ""

    if not filename:
        raise HTTPException(400, "Filename is required")

    content = await file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(413, "Maximum file size is 100 MB")

    if not content:
        raise HTTPException(400, "Uploaded file is empty")

    return filename, content


@router.post("/inspect")
async def inspect_dataset(file: UploadFile = File(...)):
    filename, content = await read_upload(file)

    try:
        return load_dataset(filename, content)
    except ValueError as exc:
        raise HTTPException(422, str(exc))
    except Exception:
        raise HTTPException(500, "Dataset processing failed")


@router.post("/prepare")
async def prepare_uploaded_dataset(
    file: UploadFile = File(...),
    selection: str = Form(...),
    network: str = Form(...),
):
    filename, content = await read_upload(file)

    try:
        selection_data = json.loads(selection)
        network_data = json.loads(network)

        if not isinstance(selection_data, dict) or not isinstance(network_data, dict):
            raise ValueError("Invalid preparation configuration")

        return prepare_dataset(filename, content, selection_data, network_data)
    except (ValueError, TypeError, json.JSONDecodeError) as exc:
        raise HTTPException(422, str(exc))
    except Exception:
        raise HTTPException(500, "Dataset preparation failed")
