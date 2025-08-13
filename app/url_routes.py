from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import random, string
from . import models, schemas, database

router = APIRouter(prefix="/urls", tags=["URLs"])

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@router.post("/shorten", response_model=schemas.URLOut)
def shorten_url(url: schemas.URLCreate, db: Session = Depends(database.get_db)):
    short_code = url.custom_alias or generate_short_code()
    existing = db.query(models.URL).filter(models.URL.short_code == short_code).first()
    if existing:
        raise HTTPException(status_code=400, detail="Short code already exists")
    db_url = models.URL(long_url=url.long_url, short_code=short_code)
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return db_url

@router.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(database.get_db)):
    db_url = db.query(models.URL).filter(models.URL.short_code == short_code, models.URL.is_active == True).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    db_url.clicks += 1
    db.commit()
    return {"long_url": db_url.long_url}
