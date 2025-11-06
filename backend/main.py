from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import JSONResponse
from utils.geocode import get_address_from_coords
from utils.email_service import send_email
from models.yolov8_model import detect_issue
from models.complaint_model import generate_complaint

app = FastAPI()

@app.post("/report")
async def report_issue(
    name: str = Form(...),
    contact: str = Form(...),
    description: str = Form(""),
    latitude: float = Form(...),
    longitude: float = Form(...),
    file: UploadFile = None
):
    # 1️⃣ Save uploaded image
    image_path = f"static/{file.filename}"
    with open(image_path, "wb") as f:
        f.write(await file.read())

    # 2️⃣ YOLOv8 Issue Detection
    issue_type = detect_issue(image_path)

    # 3️⃣ Convert lat/long to address
    address = get_address_from_coords(latitude, longitude)

    # 4️⃣ Generate formal complaint
    complaint_text = generate_complaint(
        name=name,
        contact=contact,
        issue_type=issue_type,
        address=address,
        description=description
    )

    # 5️⃣ Send email to authority
    send_email(
        to_email="noida_authority@example.com",
        subject=f"Civic Complaint: {issue_type}",
        body=complaint_text
    )

    return JSONResponse({
        "status": "success",
        "issue_detected": issue_type,
        "address": address,
        "complaint": complaint_text
    })
@app.get("/")
def root():
    return {"message": "CivicAI Backend is running!"}