from typing import Any, Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.submodel_persistence import (
    list_submodels,
    load_submodel,
    save_submodel,
)

router = APIRouter(prefix="/submodels", tags=["SubModels"])


class SaveSubModelRequest(BaseModel):
    format: Literal["neural-lab-submodel"]
    version: Literal[1]
    name: str = Field(min_length=1, max_length=85)
    nodes: list[dict[str, Any]]
    edges: list[dict[str, Any]]
    input_shape: list[int] | None = None
    output_shape: list[int] | None = None
    overwrite: bool = False


def handle_error(exc: Exception):
    if isinstance(exc, FileNotFoundError):
        raise HTTPException(404, str(exc))
    if isinstance(exc, FileExistsError):
        raise HTTPException(409, str(exc))
    if isinstance(exc, (ValueError, TypeError)):
        raise HTTPException(422, str(exc))
    raise HTTPException(500, "SubModel operation failed")


@router.get("")
def get_submodels():
    try:
        return list_submodels()
    except Exception as exc:
        handle_error(exc)


@router.get("/{name}")
def get_submodel(name: str):
    try:
        return load_submodel(name)
    except Exception as exc:
        handle_error(exc)


@router.post("")
def post_submodel(request: SaveSubModelRequest):
    try:
        return save_submodel(
            name=request.name,
            nodes=request.nodes,
            edges=request.edges,
            overwrite=request.overwrite,
            input_shape=request.input_shape,
            output_shape=request.output_shape,
        )
    except Exception as exc:
        handle_error(exc)