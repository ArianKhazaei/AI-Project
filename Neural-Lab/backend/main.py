from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.datasets import router as datasets_router
from app.api.training import router as training_router
from app.api.models import router as models_router
from app.api.projects import router as projects_router
from app.api.submodels import router as submodels_router

app = FastAPI(title="Neural Lab API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition", "X-Dataset-Metadata"],
)

app.include_router(datasets_router, prefix="/api")
app.include_router(training_router, prefix="/api")
app.include_router(models_router, prefix="/api")
app.include_router(projects_router, prefix="/api")
app.include_router(submodels_router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok", "service": "Neural Lab API"}
