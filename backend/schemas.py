from pydantic import BaseModel
from typing import List, Optional


class EligibilityOut(BaseModel):
    min_age: Optional[int] = None
    max_age: Optional[int] = None
    max_income: Optional[float] = None
    min_land_holding: Optional[float] = None
    max_land_holding: Optional[float] = None
    farmer_type: Optional[str] = None
    caste_category: Optional[List[str]] = None

    class Config:
        from_attributes = True


class SchemeCreate(BaseModel):
    name: str
    description: str
    category: str
    ministry: Optional[str] = None
    benefits: Optional[List[str]] = None
    documents_required: Optional[List[str]] = None
    official_link: Optional[str] = None
    state: Optional[str] = "All India"


class SchemeOut(SchemeCreate):
    id: int
    eligibility: Optional[EligibilityOut] = None

    class Config:
        from_attributes = True


class RecommendRequest(BaseModel):
    state: Optional[str] = None
    category: Optional[str] = None
    age: Optional[int] = None
    income: Optional[float] = None
    land_holding: Optional[float] = None
    caste_category: Optional[str] = None