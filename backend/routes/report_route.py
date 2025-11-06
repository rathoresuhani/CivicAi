from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models.report_model import Report
from database.db import get_db

router = APIRouter()

@router.get("/reports/")
def get_reports(db: Session = Depends(get_db)):
    """Fetch all reports"""
    return db.query(Report).all()

@router.post("/report/create")
def create_report(
    image_path: str,
    issue_type: str,
    latitude: float = None,
    longitude: float = None,
    db: Session = Depends(get_db)
):
    """Save a new report to the database"""
    report = Report(
        image_path=image_path,
        issue_type=issue_type,
        latitude=latitude,
        longitude=longitude
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return {"message": "Report Saved", "report": report}
