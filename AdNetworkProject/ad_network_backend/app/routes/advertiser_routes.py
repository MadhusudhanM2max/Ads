from fastapi import APIRouter, Depends, UploadFile
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Campaign, Ad
import shutil

router = APIRouter(prefix="/advertiser")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/create-campaign")
def create_campaign(name: str, budget: float, advertiser_id: int, db: Session = Depends(get_db)):
    campaign = Campaign(
        name=name,
        budget=budget,
        advertiser_id=advertiser_id
    )
    db.add(campaign)
    db.commit()
    return {"message": "Campaign created"}


@router.post("/upload-ad")
def upload_ad(
    title: str,
    target_url: str,
    campaign_id: int,
    file: UploadFile,
    db: Session = Depends(get_db)
):

    path = f"storage/ads/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    ad = Ad(
        title=title,
        target_url=target_url,
        image_url=path,
        campaign_id=campaign_id
    )

    db.add(ad)
    db.commit()

    return {"message": "Ad uploaded"}
