from pydantic import BaseModel, ConfigDict, Field


class LawyerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    specialization: str
    district: str
    court: str
    experience: int
    rating: float
    fee: int
    languages: str
    bio: str
    image: str


class BookingCreate(BaseModel):
    lawyer_id: int
    lawyer_name: str
    specialization: str
    district: str
    date: str
    mode: str
    fee: int
    notes: str = ""


class BookingOut(BookingCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: str


class ReviewCreate(BaseModel):
    lawyer_name: str
    rating: int = Field(ge=1, le=5)
    comment: str


class ReviewOut(ReviewCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    date: str


class ProfileUpdate(BaseModel):
    full_name: str
    email: str
    phone: str
    district: str
    address: str = ""


class ProfileOut(ProfileUpdate):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ArticleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category: str
    title: str
    summary: str


class IssueRequest(BaseModel):
    text: str


class IssueMatchResponse(BaseModel):
    category: str
    district: str
    advice: str
    matches: list[LawyerOut]