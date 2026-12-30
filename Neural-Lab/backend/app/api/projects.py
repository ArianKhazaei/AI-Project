from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.services.project_explorer import (
    list_projects,
    create_project,
    rename_project,
    delete_project,
    list_project_files,
    save_project_file,
)

router = APIRouter(prefix="/projects", tags=["Project Explorer"])


class CreateProjectRequest(BaseModel):
    name: str = Field(min_length=1, max_length=86)


class RenameProjectRequest(BaseModel):
    new_name: str = Field(min_length=1, max_length=86)


class SaveProjectFileRequest(BaseModel):
    path: str = Field(default="", max_length=500)
    filename: str = Field(min_length=1, max_length=180)
    content: str
    overwrite: bool = False


def handle_error(exc):
    if isinstance(exc, FileNotFoundError):
        raise HTTPException(404, str(exc))
    if isinstance(exc, FileExistsError):
        raise HTTPException(409, str(exc))
    if isinstance(exc, ValueError):
        raise HTTPException(422, str(exc))
    raise HTTPException(500, "Project operation failed")


@router.get("")
def get_projects():
    try:
        return list_projects()
    except Exception as exc:
        handle_error(exc)


@router.post("")
def post_project(request: CreateProjectRequest):
    try:
        return create_project(request.name)
    except Exception as exc:
        handle_error(exc)


@router.patch("/{name}")
def patch_project(name: str, request: RenameProjectRequest):
    try:
        return rename_project(name, request.new_name)
    except Exception as exc:
        handle_error(exc)


@router.delete("/{name}")
def remove_project(name: str):
    try:
        return delete_project(name)
    except Exception as exc:
        handle_error(exc)


@router.get("/{name}/files")
def get_project_files(
    name: str,
    path: str = Query(default="", max_length=500),
):
    try:
        return list_project_files(name, path)
    except Exception as exc:
        handle_error(exc)


@router.post("/{name}/files")
def post_project_file(name: str, request: SaveProjectFileRequest):
    try:
        return save_project_file(
            name=name,
            relative_path=request.path,
            filename=request.filename,
            content=request.content,
            overwrite=request.overwrite,
        )
    except Exception as exc:
        handle_error(exc)
