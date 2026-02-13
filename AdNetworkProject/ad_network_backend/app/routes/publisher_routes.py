from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import PublisherApp

router = APIRouter(prefix="/publisher")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/add-app")
def add_app(app_name: str, publisher_id: int, db: Session = Depends(get_db)):

    app = PublisherApp(
        app_name=app_name,
        publisher_id=publisher_id
    )

    db.add(app)
    db.commit()

    return {"message": "App added"}
