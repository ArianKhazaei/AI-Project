import ast
import sys
import subprocess
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
REPORT = PROJECT / "report" / "backend-comprehensive-audit.txt"
REPORT.parent.mkdir(exist_ok=True)

results = []

def run(name, command, cwd=ROOT):
    try:
        p = subprocess.run(
            command, cwd=cwd, capture_output=True,
            text=True, errors="replace"
        )
        results.append((name, p.returncode == 0, p.stdout + p.stderr))
    except Exception as e:
        results.append((name, False, str(e)))

# Source scan: backend only, exclude backups and environments
files = [
    p for p in ROOT.rglob("*.py")
    if not any(x in p.parts for x in (
        "backup", "venv", ".venv", "__pycache__", ".pytest_cache"
    ))
]

# Syntax
errors = []
for p in files:
    try:
        ast.parse(p.read_text(encoding="utf-8-sig"))
    except Exception as e:
        errors.append(f"{p.relative_to(ROOT)}: {e}")

results.append((
    "Python Syntax",
    not errors,
    "\n".join(errors) if errors else f"{len(files)} files passed"
))

# Actual backend tests
if (ROOT / "tests").is_dir():
    run("Full Backend Tests", [
        sys.executable, "-m", "pytest",
        "tests", "-q", "--tb=short"
    ])
    run("Test Collection", [
        sys.executable, "-m", "pytest",
        "tests", "--collect-only", "-q"
    ])
else:
    results.append(("Full Backend Tests", False, "backend/tests directory missing"))

# Compile
if (ROOT / "app").is_dir():
    run("Backend Compileall", [
        sys.executable, "-m", "compileall", "-q", "app"
    ])
else:
    results.append(("Backend Compileall", False, "backend/app directory missing"))

# Dependencies
run("Dependency Check", [
    sys.executable, "-m", "pip", "check"
])

# Inventory
app_files = [p for p in files if "app" in p.parts]
test_files = [p for p in files if "tests" in p.parts]

# Detect actual FastAPI route decorators
routes = []
for p in app_files:
    try:
        tree = ast.parse(p.read_text(encoding="utf-8-sig"))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for dec in node.decorator_list:
                if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Attribute):
                    method = dec.func.attr.lower()
                    if method in ("get", "post", "put", "patch", "delete", "websocket"):
                        path = ast.unparse(dec.args[0]) if dec.args else "?"
                        routes.append(
                            f"{p.relative_to(ROOT)} | {method.upper()} {path}"
                        )
    except Exception:
        pass

results.append((
    "Source Inventory",
    True,
    f"Python files: {len(files)}\n"
    f"Application files: {len(app_files)}\n"
    f"Test files: {len(test_files)}\n"
    f"FastAPI route decorators: {len(routes)}"
))

required = ["app", "app/api", "app/services", "app/engine", "tests"]
missing = [x for x in required if not (ROOT / x).exists()]
results.append((
    "Backend Structure",
    not missing,
    "Missing: " + ", ".join(missing) if missing else "All core directories exist"
))

with REPORT.open("w", encoding="utf-8") as f:
    f.write("NEURAL LAB - BACKEND COMPREHENSIVE AUDIT V2\n")
    f.write(f"Date: {datetime.now().isoformat()}\n")
    f.write(f"Backend: {ROOT}\n")
    f.write("=" * 65 + "\n")

    for name, passed, output in results:
        f.write(f"\n[{'PASS' if passed else 'FAIL'}] {name}\n")
        f.write("-" * 50 + "\n")
        f.write(output.strip() + "\n")

    f.write("\n\nACTUAL API ROUTES\n" + "=" * 65 + "\n")
    f.write("\n".join(sorted(set(routes))) or "No routes detected")

    failed = [r for r in results if not r[1]]
    f.write(f"\n\nSUMMARY: {len(results)-len(failed)} PASSED / {len(failed)} FAILED\n")

print(f"Report: {REPORT}")
print(f"Checks: {len(results)} | Passed: {len(results)-len(failed)} | Failed: {len(failed)}")
