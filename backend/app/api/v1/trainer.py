from fastapi import APIRouter, BackgroundTasks
from app.models.schemas import TrainRequest, TrainResponse
from app.services.llm_training import training_service
import uuid

router = APIRouter()

def run_training_task(job_id: str, data_path: str, max_steps: int):
    # This would update a database with status
    print(f"Starting job {job_id}...")
    training_service.train_adapter(data_path, output_name=f"adapter_{job_id}", max_steps=max_steps)
    print(f"Job {job_id} completed.")

@router.post("/train-adapter", response_model=TrainResponse)
async def train_adapter(request: TrainRequest, background_tasks: BackgroundTasks):
    job_id = f"train_{uuid.uuid4().hex[:8]}"
    
    # Offload to background task
    background_tasks.add_task(run_training_task, job_id, request.training_data_path, request.max_steps)
    
    return TrainResponse(
        job_id=job_id,
        status="queued",
        message="Training job submitted."
    )
