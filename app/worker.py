from celery import Celery
import os
from app.ocr_engine import extract_aadhaar_info

# Initialize Celery
# Broker and Backend point to the Redis service defined in docker-compose
celery_app = Celery(
    "aadhaar_worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

@celery_app.task(name="digitize_aadhaar")
def digitize_aadhaar_task(file_path: str):
    """
    Background task that receives a file path, runs OCR,
    and returns the JSON result.
    """
    # Run the extraction logic
    result = extract_aadhaar_info(file_path)
    
    # Optional: Clean up file after processing
    # if os.path.exists(file_path):
    #     os.remove(file_path)
        
    return result