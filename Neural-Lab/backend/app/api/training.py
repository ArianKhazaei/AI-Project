import asyncio
from queue import Empty

from fastapi import APIRouter, BackgroundTasks, HTTPException, WebSocket
from fastapi import WebSocketDisconnect
from pydantic import BaseModel

from app.services.training_jobs import (
    create_training_job,
    execute_training_job,
    get_training_job,
    control_training_job,
    subscribe_training_job,
    unsubscribe_training_job,
)

router = APIRouter(prefix="/training", tags=["Training"])


class TrainingStartRequest(BaseModel):
    prepared_id: str
    network: dict


@router.post("/start", status_code=202)
def start_training(
    request: TrainingStartRequest,
    background_tasks: BackgroundTasks,
):
    try:
        job_id = create_training_job(
            request.prepared_id,
            request.network,
        )
    except KeyError as exc:
        raise HTTPException(404, str(exc))
    except ValueError as exc:
        raise HTTPException(422, str(exc))

    background_tasks.add_task(execute_training_job, job_id)

    return {"job_id": job_id, "status": "queued"}


@router.get("/{job_id}")
def training_status(job_id: str):
    job = get_training_job(job_id)
    if job is None:
        raise HTTPException(404, "Training job not found")
    return job


def _control(job_id, action):
    try:
        result = control_training_job(job_id, action)
    except ValueError as exc:
        raise HTTPException(409, str(exc))

    if result is None:
        raise HTTPException(404, "Training job not found")

    return {"job_id": job_id, "action": action, **result}


@router.post("/{job_id}/pause")
def pause_training(job_id: str):
    return _control(job_id, "pause")


@router.post("/{job_id}/resume")
def resume_training(job_id: str):
    return _control(job_id, "resume")


@router.post("/{job_id}/step")
def step_training(job_id: str):
    return _control(job_id, "step")


@router.websocket("/{job_id}/ws")
async def training_events(websocket: WebSocket, job_id: str):
    subscription = subscribe_training_job(job_id)
    if subscription is None:
        await websocket.close(code=1008, reason="Training job not found")
        return

    subscriber, snapshot = subscription
    await websocket.accept()

    try:
        await websocket.send_json({
            "type": "snapshot",
            **snapshot,
        })


        while True:
            try:
                event = await asyncio.to_thread(
                    subscriber.get, True, 15
                )
                await websocket.send_json(event)
            except Empty:
                job = get_training_job(job_id)
                if job is None:
                    break

                await websocket.send_json({
                    "type": "heartbeat",
                    "status": job["status"],
                })

                if job["status"] in ("completed", "failed"):
                    break

    except WebSocketDisconnect:
        pass
    finally:
        unsubscribe_training_job(job_id, subscriber)

