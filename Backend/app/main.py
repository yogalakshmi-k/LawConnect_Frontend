from contextlib import asynccontextmanager
from datetime import date
import re
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import Base, SessionLocal, engine, get_db
from .models import Article, Booking, Lawyer, Profile, Review
from .schemas import (
    ArticleOut,
    BookingCreate,
    BookingOut,
    IssueMatchResponse,
    IssueRequest,
    LawyerOut,
    ProfileOut,
    ProfileUpdate,
    ReviewCreate,
    ReviewOut,
)
from .seed import seed_database


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(title="LawConnect API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Tighten to your frontend origin in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def classify_issue(text: str) -> tuple[str, str]:
    lower = text.lower()
    category = "Civil Law"
    if re.search(r"(land|property|plot|patta|rent|tenant|house|deed)", lower):
        category = "Property & Real Estate"
    elif re.search(r"(divorce|marriage|custody|family|alimony)", lower):
        category = "Family Law"
    elif re.search(r"(bail|fir|police|theft|assault|criminal|cheat)", lower):
        category = "Criminal Law"
    elif re.search(r"(cyber|online|upi|scam|fraud|hack|phishing)", lower):
        category = "Cyber Law"
    elif re.search(r"(company|startup|business|gst|contract|corporate)", lower):
        category = "Corporate Law"

    district = "All"
    if re.search(r"(trichy|tiruchirappalli)", lower):
        district = "Tiruchirappalli"
    elif "chennai" in lower:
        district = "Chennai"
    elif "coimbatore" in lower:
        district = "Coimbatore"
    elif "madurai" in lower:
        district = "Madurai"

    return category, district


@app.get("/api/lawyers", response_model=list[LawyerOut])
def list_lawyers(
    district: str = Query("All"),
    specialization: str = Query("All"),
    query: str = Query(""),
    db: Session = Depends(get_db),
):
    q = db.query(Lawyer)
    if district != "All":
        q = q.filter(Lawyer.district == district)
    if specialization != "All":
        q = q.filter(Lawyer.specialization == specialization)
    lawyers = q.all()

    if query.strip():
        needle = query.strip().lower()
        lawyers = [
            l
            for l in lawyers
            if needle in l.name.lower()
            or needle in l.specialization.lower()
            or needle in l.district.lower()
            or needle in l.court.lower()
        ]
    return lawyers


@app.get("/api/lawyers/{lawyer_id}", response_model=LawyerOut)
def get_lawyer(lawyer_id: int, db: Session = Depends(get_db)):
    lawyer = db.query(Lawyer).filter(Lawyer.id == lawyer_id).first()
    if not lawyer:
        raise HTTPException(status_code=404, detail="Lawyer not found")
    return lawyer


@app.post("/api/ai/match", response_model=IssueMatchResponse)
def match_issue(payload: IssueRequest, db: Session = Depends(get_db)):
    category, district = classify_issue(payload.text)
    q = db.query(Lawyer).filter(Lawyer.specialization == category)
    if district != "All":
        q = q.filter(Lawyer.district == district)
    matches = q.all()

    return IssueMatchResponse(
        category=category,
        district="All Districts" if district == "All" else district,
        advice=(
            f"This looks like a {category} matter. Gather relevant IDs, agreements, "
            "notices, or screenshots before your consultation."
        ),
        matches=matches,
    )


@app.get("/api/bookings", response_model=list[BookingOut])
def list_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).order_by(Booking.id.desc()).all()


@app.post("/api/bookings", response_model=BookingOut, status_code=201)
def create_booking(payload: BookingCreate, db: Session = Depends(get_db)):
    booking = Booking(**payload.model_dump(), status="Confirmed")
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


@app.patch("/api/bookings/{booking_id}/cancel", response_model=BookingOut)
def cancel_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    booking.status = "Cancelled"
    db.commit()
    db.refresh(booking)
    return booking


@app.get("/api/reviews", response_model=list[ReviewOut])
def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).order_by(Review.id.desc()).all()


@app.post("/api/reviews", response_model=ReviewOut, status_code=201)
def create_review(payload: ReviewCreate, db: Session = Depends(get_db)):
    review = Review(
        lawyer_name=payload.lawyer_name,
        rating=payload.rating,
        date=date.today().isoformat(),
        comment=payload.comment,
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


@app.get("/api/articles", response_model=list[ArticleOut])
def list_articles(db: Session = Depends(get_db)):
    return db.query(Article).all()


@app.get("/api/profile", response_model=ProfileOut)
def get_profile(db: Session = Depends(get_db)):
    profile = db.query(Profile).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile


@app.put("/api/profile", response_model=ProfileOut)
def update_profile(payload: ProfileUpdate, db: Session = Depends(get_db)):
    profile = db.query(Profile).first()
    if not profile:
        profile = Profile(**payload.model_dump())
        db.add(profile)
    else:
        for key, value in payload.model_dump().items():
            setattr(profile, key, value)
    db.commit()
    db.refresh(profile)
    return profile