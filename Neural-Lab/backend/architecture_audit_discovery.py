import ast
import pathlib
import importlib.metadata

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parent / "report" / "architecture-audit-discovery.txt"

EXCLUDE = {
    ".git", "__pycache__", ".pytest_cache",
    "venv", ".venv", "backup", "node_modules"
}

lines = []

def write(value=""):
    lines.append(str(value))

write("NEURAL LAB - ARCHITECTURE BACKEND AUDIT DISCOVERY")
write("=" * 65)
write(f"Backend: {ROOT}")
write()

write("[ROOT FILES]")
for p in sorted(ROOT.iterdir()):
    if p.name not in EXCLUDE:
        write(f"{p.name}/" if p.is_dir() else p.name)

write("\n[PYTHON FILES / CLASSES / FUNCTIONS / ROUTES]")

for p in sorted(ROOT.rglob("*.py")):
    if any(x in EXCLUDE for x in p.parts):
        continue

    try:
        source = p.read_text(encoding="utf-8")
        tree = ast.parse(source)
    except Exception as e:
        write(f"\nERROR {p.relative_to(ROOT)}: {e}")
        continue

    write(f"\nFILE: {p.relative_to(ROOT)}")

    for node in ast.walk(tree):
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            if isinstance(node, ast.ClassDef):
                write(f"  CLASS: {node.name}")
            else:
                args = [a.arg for a in node.args.args]
                write(f"  FUNCTION: {node.name}({', '.join(args)})")

                for decorator in node.decorator_list:
                    try:
                        dec = ast.unparse(decorator)
                        if any(x in dec.lower() for x in (
                            "get(", "post(", "put(", "patch(",
                            "delete(", "websocket("
                        )):
                            write(f"    ROUTE: {dec}")
                    except Exception:
                        pass

write("\n[APP / ROUTER REGISTRATION]")

for p in sorted(ROOT.rglob("*.py")):
    if any(x in EXCLUDE for x in p.parts):
        continue

    try:
        source = p.read_text(encoding="utf-8")
    except Exception:
        continue

    for i, line in enumerate(source.splitlines(), 1):
        if any(x in line for x in (
            "FastAPI(", "include_router(", "APIRouter(", "lifespan="
        )):
            write(f"{p.relative_to(ROOT)}:{i}: {line.strip()}")

write("\n[ARCHITECTURE / GRAPH / MODEL / PACKAGE REFERENCES]")

keywords = (
    "architecture", "graph", "compiler", "ailab", "package",
    "checkpoint", "state_dict", "weights", "bias", "rnn",
    "lstm", "gru", "conv2d", "batchnorm", "maxpool",
    "flatten", "dropout", "activation"
)

for p in sorted(ROOT.rglob("*.py")):
    if any(x in EXCLUDE for x in p.parts):
        continue

    try:
        source = p.read_text(encoding="utf-8").splitlines()
    except Exception:
        continue

    hits = [
        (i, line.strip())
        for i, line in enumerate(source, 1)
        if any(k in line.lower() for k in keywords)
    ]

    if hits:
        write(f"\nFILE: {p.relative_to(ROOT)}")
        for i, line in hits[:45]:
            write(f"  {i}: {line}")

write("\n[TEST FILE INVENTORY]")

for p in sorted(ROOT.rglob("test_*.py")):
    if not any(x in EXCLUDE for x in p.parts):
        write(str(p.relative_to(ROOT)))

write("\n[DEPENDENCY VERSIONS]")

for name in (
    "fastapi", "starlette", "pydantic", "pytest",
    "httpx", "torch", "numpy", "opencv-python",
    "wsproto", "h11"
):
    try:
        write(f"{name}: {importlib.metadata.version(name)}")
    except Exception:
        write(f"{name}: NOT INSTALLED")

write("\n[DEPENDENCY FILES]")

for pattern in (
    "requirements*.txt", "pyproject.toml",
    "setup.cfg", "Pipfile", "environment.yml"
):
    for p in ROOT.rglob(pattern):
        if any(x in EXCLUDE for x in p.parts):
            continue

        write(f"\nFILE: {p.relative_to(ROOT)}")

        try:
            for line in p.read_text(encoding="utf-8").splitlines()[:150]:
                write("  " + line)
        except Exception as e:
            write(f"  READ ERROR: {e}")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(lines), encoding="utf-8")

print(f"Report: {OUT}")
print(f"Size: {OUT.stat().st_size:,} bytes")
