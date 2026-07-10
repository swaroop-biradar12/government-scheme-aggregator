from sqlalchemy import Column, Integer, String, JSON, ForeignKey, Float
from database import Base
from sqlalchemy.orm import relationship

class Scheme(Base):
    __tablename__ = "schemes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    category = Column(String)
    ministry = Column(String)
    benefits = Column(JSON)              # list of strings
    documents_required = Column(JSON)    # list of strings
    official_link = Column(String)
    state = Column(String, default="All India")
    eligibility = relationship("Eligibility", back_populates="scheme", uselist=False, cascade="all, delete-orphan")
    
class Eligibility(Base):
    __tablename__ = "eligibility"

    id = Column(Integer, primary_key=True, index=True)
    scheme_id = Column(Integer, ForeignKey("schemes.id"), unique=True)

    min_age = Column(Integer, nullable=True)
    max_age = Column(Integer, nullable=True)
    max_income = Column(Float, nullable=True)          # annual income ceiling in ₹, None = no limit
    min_land_holding = Column(Float, nullable=True)     # acres, None = no minimum
    max_land_holding = Column(Float, nullable=True)     # acres, None = no maximum
    farmer_type = Column(String, nullable=True)
    caste_category = Column(JSON, nullable=True)         # list like ["SC","ST","OBC","General"], None = all

    scheme = relationship("Scheme", back_populates="eligibility")    