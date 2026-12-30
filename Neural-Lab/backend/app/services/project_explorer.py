import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
SAVES_ROOT = PROJECT_ROOT / "saves"
NAME_PATTERN = re.compile(r"^[\w.-]{1,80}$", re.UNICODE)


def _now():
    return datetime.now(timezone.utc).isoformat()


def _normalize_name(name: str) -> str:
    if not isinstance(name, str):
        raise ValueError("Invalid project name")
    name = name.strip()
    if name.lower().endswith(".ailab"):
        name = name[:-6]

    if (
        not name
        or name in {".", ".."}
        or not NAME_PATTERN.fullmatch(name)
        or name.startswith(".")
    ):
        raise ValueError("Invalid project name")

    return name


def _project_path(name: str) -> Path:
    normalized = _normalize_name(name)
    return SAVES_ROOT / f"{normalized}.ailab"


def _read_manifest(project_path: Path) -> dict:
    manifest_path = project_path / "manifest.json"

    if not manifest_path.is_file():
        return {}

    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def _write_manifest(project_path: Path, manifest: dict):
    manifest["updated_at"] = _now()
    (project_path / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def list_projects() -> dict:
    SAVES_ROOT.mkdir(parents=True, exist_ok=True)
    projects = []

    for path in SAVES_ROOT.glob("*.ailab"):
        if not path.is_dir() or path.is_symlink():
            continue

        manifest = _read_manifest(path)
        projects.append({
            "name": path.stem,
            "format": manifest.get("format"),
            "version": manifest.get("version"),
            "created_at": manifest.get("created_at"),
            "updated_at": manifest.get("updated_at"),
            "sections": manifest.get("sections", {}),
            "has_model": (
                (path / "model" / "architecture.json").is_file()
                or (path / "model" / "model.json").is_file()
                or (path / "model.json").is_file()
            ),
        })

    projects.sort(key=lambda item: item["name"].casefold())
    return {"projects": projects, "count": len(projects)}


def create_project(name: str) -> dict:
    project_path = _project_path(name)
    SAVES_ROOT.mkdir(parents=True, exist_ok=True)

    # Case-insensitive duplicate prevention keeps behavior consistent on Windows.
    if any(item.name.casefold() == project_path.name.casefold()
           for item in SAVES_ROOT.glob("*.ailab")):
        raise FileExistsError("A project with this name already exists")

    try:
        project_path.mkdir(exist_ok=False)
        (project_path / "model").mkdir()
        (project_path / "data").mkdir()
        (project_path / "weights").mkdir()

        now = _now()
        manifest = {
            "format": "neural-lab-project",
            "version": 1,
            "created_at": now,
            "updated_at": now,
            "sections": {},
        }
        _write_manifest(project_path, manifest)
    except FileExistsError:
        raise FileExistsError("A project with this name already exists")
    except Exception:
        # Remove partially initialized projects after an I/O failure.
        if project_path.exists() and project_path.is_dir() and not project_path.is_symlink():
            shutil.rmtree(project_path, ignore_errors=True)
        raise

    return {"name": project_path.stem, "created": True}


def rename_project(name: str, new_name: str) -> dict:
    source = _project_path(name)
    destination = _project_path(new_name)

    if not source.is_dir() or source.is_symlink():
        raise FileNotFoundError("Project not found")

    if source.name.casefold() == destination.name.casefold():
        return {"old_name": source.stem, "name": source.stem, "renamed": False}

    if any(item.name.casefold() == destination.name.casefold()
           for item in SAVES_ROOT.glob("*.ailab")):
        raise FileExistsError("A project with this name already exists")

    source.rename(destination)

    manifest = _read_manifest(destination)
    if manifest:
        _write_manifest(destination, manifest)

    return {"old_name": source.stem, "name": destination.stem, "renamed": True}


def delete_project(name: str) -> dict:
    project_path = _project_path(name)

    if not project_path.is_dir() or project_path.is_symlink():
        raise FileNotFoundError("Project not found")

    shutil.rmtree(project_path)
    return {"name": project_path.stem, "deleted": True}


def list_project_files(name: str, relative_path: str = "") -> dict:
    project_path = _project_path(name)

    if not project_path.is_dir() or project_path.is_symlink():
        raise FileNotFoundError("Project not found")

    relative = Path(relative_path or ".")

    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError("Invalid directory path")

    target = (project_path / relative).resolve()
    root = project_path.resolve()

    if not target.is_relative_to(root):
        raise ValueError("Invalid directory path")

    if not target.exists():
        raise FileNotFoundError("Directory not found")

    if not target.is_dir():
        raise ValueError("The requested path is not a directory")

    entries = []

    for item in target.iterdir():
        if item.is_symlink():
            continue

        try:
            stat = item.stat()
            is_directory = item.is_dir()

            entries.append({
                "name": item.name,
                "type": "directory" if is_directory else "file",
                "size": None if is_directory else stat.st_size,
                "modified_at": datetime.fromtimestamp(
                    stat.st_mtime, timezone.utc
                ).isoformat(),
            })
        except OSError:
            continue

    entries.sort(key=lambda item: (
        item["type"] != "directory",
        item["name"].casefold(),
    ))

    displayed_path = relative.as_posix()
    if displayed_path == ".":
        displayed_path = ""

    return {
        "project": project_path.stem,
        "path": displayed_path,
        "entries": entries,
        "count": len(entries),
    }


def save_project_file(
    name: str,
    relative_path: str,
    filename: str,
    content: str,
    overwrite: bool = False,
) -> dict:
    project_path = _project_path(name)

    if not project_path.is_dir() or project_path.is_symlink():
        raise FileNotFoundError("Project not found")

    relative = Path(relative_path or ".")

    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError("Invalid directory path")

    root = project_path.resolve()
    target_dir = project_path

    for part in relative.parts:
        if part in {"", "."}:
            continue
        target_dir = target_dir / part
        if target_dir.is_symlink():
            raise ValueError("Symbolic links are not allowed")

    target_dir = target_dir.resolve()

    if not target_dir.is_relative_to(root):
        raise ValueError("Invalid directory path")

    if not target_dir.is_dir():
        raise FileNotFoundError("Directory not found")

    if (
        not filename
        or filename in {".", ".."}
        or Path(filename).name != filename
        or not re.fullmatch(r"[\\w.-]{1,180}", filename, re.UNICODE)
        or filename.startswith(".")
    ):
        raise ValueError("Invalid file name")

    target = target_dir / filename

    if target.is_symlink():
        raise ValueError("Symbolic links are not allowed")

    if target.exists() and not target.is_file():
        raise ValueError("Target is not a file")

    if target.exists() and not overwrite:
        raise FileExistsError("A file with this name already exists")

    target.write_text(content, encoding="utf-8")

    return {
        "project": project_path.stem,
        "path": relative.as_posix() if relative.as_posix() != "." else "",
        "filename": filename,
        "saved": True,
        "size": target.stat().st_size,
    }
