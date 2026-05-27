from fastapi import FastAPI, UploadFile, File, HTTPException
from app.worker import digitize_aadhaar_task
from celery.result import AsyncResult
import shutil
import os
import uuid

app = FastAPI(title="Aadhaar Digitizer API")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# @app.post("/digitize", status_code=202)
# async def upload_aadhaar(file: UploadFile = File(...)):
#     """
#     Uploads an image, saves it to disk, and triggers a Celery task.
#     Returns a Task ID.
#     """
#     # 1. Generate unique filename
#     file_extension = file.filename.split(".")[-1]
#     unique_filename = f"{uuid.uuid4()}.{file_extension}"
#     file_path = os.path.join(UPLOAD_DIR, unique_filename)

#     # 2. Save file to shared volume
#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     # 3. Trigger Celery Task
#     task = digitize_aadhaar_task.delay(file_path)
# Inside main.py, update the upload_aadhaar function
@app.post("/digitize", status_code=202)
async def upload_aadhaar(file: UploadFile = File(...)):
    file_extension = file.filename.split(".")[-1].lower()
    
    # Validation: Allow PDFs and common images
    if file_extension not in ["jpg", "jpeg", "png", "pdf"]:
        raise HTTPException(status_code=400, detail="Invalid file type. Upload PDF or Image.")

    unique_filename = f"{uuid.uuid4()}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    task = digitize_aadhaar_task.delay(file_path)
    return {"task_id": task.id, "status_url": f"/status/{task.id}"}

    return {
        "task_id": task.id,
        "message": "File uploaded and processing started.",
        "status_url": f"/status/{task.id}"
    }

@app.get("/status/{task_id}")
async def get_status(task_id: str):
    """
    Check the status of the background processing task.
    """
    task_result = AsyncResult(task_id)

    if task_result.state == 'PENDING':
        return {"task_id": task_id, "status": "Processing..."}
    
    elif task_result.state == 'SUCCESS':
        return {
            "task_id": task_id, 
            "status": "Completed", 
            "data": task_result.result
        }
    
    elif task_result.state == 'FAILURE':
        return {
            "task_id": task_id, 
            "status": "Failed", 
            "error": str(task_result.result)
        }