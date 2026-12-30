from copy import deepcopy
from queue import Queue
from threading import RLock
from uuid import uuid4

from app.services.dataset_preparer import PREPARED_DATASETS
from app.engine.training_engine import train_model
from app.engine.training_control import TrainingControl

TRAINING_JOBS = {}
_JOBS_LOCK = RLock()


def create_training_job(prepared_id, network):
    if not isinstance(network, dict):
        raise ValueError("Network configuration must be an object")

    with _JOBS_LOCK:
        prepared = PREPARED_DATASETS.get(prepared_id)
        if prepared is None:
            raise KeyError("Prepared dataset not found")

        if prepared["task"] != network.get("task"):
            raise ValueError("Network task does not match prepared dataset")

        job_id = str(uuid4())
        TRAINING_JOBS[job_id] = {
            "id": job_id,
            "prepared_id": prepared_id,
            "status": "queued",
            "error": None,
            "result": None,
            "history": [],
            "events": [],
            "subscribers": set(),
            "control": TrainingControl(),
            "progress": None,
            "network": deepcopy(network),
            "preprocessing": deepcopy(prepared.get("preprocessing", [])),
            "classes": deepcopy(prepared.get("classes", [])),
        }

    return job_id


def _publish(job_id, event):
    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)
        if job is None:
            return

        job["events"].append(event)
        if event["type"] == "epoch":
            job["history"].append({
                key: value for key, value in event.items()
                if key in (
                    "epoch", "train_loss", "train_accuracy",
                    "validation_loss", "validation_accuracy",
                )
            })
        if event["type"] == "batch":
            job["progress"] = event

        for subscriber in tuple(job["subscribers"]):
            subscriber.put(event)


def execute_training_job(job_id):
    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)
        if job is None or job["status"] != "queued":
            return

        job["status"] = "running"
        prepared = PREPARED_DATASETS.get(job["prepared_id"])

    try:
        if prepared is None:
            raise ValueError("Prepared dataset no longer exists")

        result = train_model(
            job["network"],
            prepared,
            control=job["control"],
            progress_callback=lambda event: _publish(job_id, event),
        )

        with _JOBS_LOCK:
            job["result"] = result
            job["history"] = result["history"]
            job["status"] = "completed"
            event = {"type": "status", "status": "completed"}
            job["events"].append(event)
            for subscriber in tuple(job["subscribers"]):
                subscriber.put(event)

    except Exception as exc:
        with _JOBS_LOCK:
            job["error"] = str(exc)
            job["status"] = "failed"
            event = {
                "type": "status",
                "status": "failed",
                "error": str(exc),
            }
            job["events"].append(event)
            for subscriber in tuple(job["subscribers"]):
                subscriber.put(event)


def control_training_job(job_id, action):
    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)
        if job is None:
            return None

        if job["status"] != "running":
            raise ValueError("Training job is not running")

        control = job["control"]

        if action == "pause":
            control.pause()
        elif action == "resume":
            control.resume()
        elif action == "step":
            if not control.step():
                raise ValueError("Step requires a paused training job")
        else:
            raise ValueError("Unsupported training control action")

        state = control.snapshot()
        event = {
            "type": "control",
            "action": action,
            **state,
        }
        job["events"].append(event)

        for subscriber in tuple(job["subscribers"]):
            subscriber.put(event)

        return state


def subscribe_training_job(job_id):
    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)
        if job is None:
            return None

        subscriber = Queue()
        job["subscribers"].add(subscriber)

        snapshot = {
            "id": job["id"],
            "status": job["status"],
            "error": job["error"],
            "history": list(job["history"]),
            "progress": job["progress"],
            "control": job["control"].snapshot(),
            "events": list(job["events"]),
        }

        return subscriber, snapshot


def unsubscribe_training_job(job_id, subscriber):
    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)
        if job is not None:
            job["subscribers"].discard(subscriber)


def get_training_job(job_id):
    with _JOBS_LOCK:
        job = TRAINING_JOBS.get(job_id)
        if job is None:
            return None

        result = job["result"]
        return {
            "id": job["id"],
            "prepared_id": job["prepared_id"],
            "status": job["status"],
            "error": job["error"],
            "history": list(job["history"]),
            "progress": job["progress"],
            "control": job["control"].snapshot(),
            "result": (
                {
                    "device": result["device"],
                    "loss": result["loss"],
                    "config": result["config"],
                    "epochs_completed": result["epochs_completed"],
                    "samples_trained": result["samples_trained"],
                    "validation_samples": result["validation_samples"],
                }
                if result is not None else None
            ),
        }


def clear_training_jobs():
    with _JOBS_LOCK:
        TRAINING_JOBS.clear()
