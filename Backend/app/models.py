from sqlalchemy import Column, Float, Integer, String, Text
from .database import Base


class Lawyer(Base):
    __tablename__ = "lawyers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    specialization = Column(String(100), index=True, nullable=False)
    district = Column(String(100), index=True, nullable=False)
    court = Column(String(140), nullable=False)
    experience = Column(Integer, nullable=False)
    rating = Column(Float, nullable=False)
    fee = Column(Integer, nullable=False)
    languages = Column(String(100), nullable=False)
    bio = Column(Text, nullable=False)
    image = Column(String(255), nullable=False)


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    lawyer_id = Column(Integer, nullable=False)
    lawyer_name = Column(String(120), nullable=False)
    specialization = Column(String(100), nullable=False)
    district = Column(String(100), nullable=False)
    date = Column(String(30), nullable=False)
    mode = Column(String(50), nullable=False)
    fee = Column(Integer, nullable=False)
    status = Column(String(30), default="Confirmed", nullable=False)
    notes = Column(Text, default="", nullable=False)


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    lawyer_name = Column(String(120), nullable=False)
    rating = Column(Integer, nullable=False)
    date = Column(String(30), nullable=False)
    comment = Column(Text, nullable=False)


class Profile(Base):
    __tablename__ = "profile"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(120), nullable=False)
    phone = Column(String(40), nullable=False)
    district = Column(String(100), nullable=False)
    address = Column(Text, default="", nullable=False)


class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(80), nullable=False)
    title = Column(String(180), nullable=False)
    summary = Column(Text, nullable=False)