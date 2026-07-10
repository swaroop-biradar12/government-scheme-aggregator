from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List
from sqlalchemy import or_
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine, get_db
import models
import schemas

# Create the schemes table if it doesn't already exist
Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"status": "ok"}


@app.post("/schemes", response_model=schemas.SchemeOut)
def create_scheme(scheme: schemas.SchemeCreate, db: Session = Depends(get_db)):
    db_scheme = models.Scheme(**scheme.dict())
    db.add(db_scheme)
    db.commit()
    db.refresh(db_scheme)
    return db_scheme


@app.get("/schemes", response_model=List[schemas.SchemeOut])
def list_schemes(category: str = None, state: str = None, db: Session = Depends(get_db)):
    query = db.query(models.Scheme)
    if category:
        query = query.filter(models.Scheme.category.ilike(f"%{category}%"))
    if state:
        query = query.filter(models.Scheme.state.ilike(f"%{state}%"))
    return query.all()



@app.get("/scheme/{scheme_id}", response_model=schemas.SchemeOut)
def get_scheme(scheme_id: int, db: Session = Depends(get_db)):
    scheme = db.query(models.Scheme).filter(models.Scheme.id == scheme_id).first()
    if not scheme:
        raise HTTPException(status_code=404, detail="Scheme not found")
    return scheme

@app.get("/search", response_model=List[schemas.SchemeOut])
def search_schemes(q: str, db: Session = Depends(get_db)):
    results = db.query(models.Scheme).filter(
        or_(
            models.Scheme.name.ilike(f"%{q}%"),
            models.Scheme.description.ilike(f"%{q}%")
        )
    ).all()
    return results

@app.post("/recommend", response_model=List[schemas.SchemeOut])
def recommend_schemes(payload: schemas.RecommendRequest, db: Session = Depends(get_db)):
    query = db.query(models.Scheme)

    if payload.state:
        query = query.filter(
            or_(models.Scheme.state.ilike(f"%{payload.state}%"), models.Scheme.state == "All India")
        )
    if payload.category:
        query = query.filter(models.Scheme.category.ilike(f"%{payload.category}%"))

    candidates = query.all()
    matched = []

    for scheme in candidates:
        elig = scheme.eligibility
        if elig is None:
            matched.append(scheme)
            continue

        if payload.age is not None:
            if elig.min_age is not None and payload.age < elig.min_age:
                continue
            if elig.max_age is not None and payload.age > elig.max_age:
                continue

        if payload.income is not None and elig.max_income is not None:
            if payload.income > elig.max_income:
                continue

        if payload.land_holding is not None:
            if elig.min_land_holding is not None and payload.land_holding < elig.min_land_holding:
                continue
            if elig.max_land_holding is not None and payload.land_holding > elig.max_land_holding:
                continue

        if payload.caste_category and elig.caste_category:
            if payload.caste_category not in elig.caste_category:
                continue

        matched.append(scheme)

    return matched