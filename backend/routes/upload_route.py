from fastapi import APIRouter, UploadFile, File
from utils.save_file import save_uploaded_file
from models.detect_issue import analyze_issue

router = APIRouter()

@router.post("/upload/")
async def upload_image(file: UploadFile = File(...)):
    """
    1. Save uploaded image
    2. Run issue detection
    3. Return saved image path + detected issue
    """
    saved_path = save_uploaded_file(file)
    issue = analyze_issue(saved_path)

    return {
        "file_path": saved_path,
        "issue_detected": issue
    }


