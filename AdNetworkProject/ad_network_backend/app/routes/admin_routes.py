from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Campaign

router = APIRouter(prefix="/admin")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.put("/approve/{campaign_id}")
def approve_campaign(campaign_id: int, db: Session = Depends(get_db)):

    campaign = db.query(Campaign).get(campaign_id)
    campaign.status = "approved"

    db.commit()

    return {"message": "Campaign approved"}
