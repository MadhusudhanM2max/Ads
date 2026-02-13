from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Ad, Campaign

router = APIRouter(prefix="/ads")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/fetch")
def fetch_ad(db: Session = Depends(get_db)):

    ad = (
        db.query(Ad)
        .join(Campaign)
        .filter(Campaign.status == "approved")
        .first()
    )

    if not ad:
        return {"message": "No ads available"}

    return {
        "image_url": f"http://127.0.0.1:8000/{ad.image_url}",
        "target_url": ad.target_url
    }
