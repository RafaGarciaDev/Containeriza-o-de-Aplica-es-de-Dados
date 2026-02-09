from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

from app.database import Base

# SQLAlchemy Models
class DataRecord(Base):
    __tablename__ = "data_records"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    value = Column(Float, nullable=False)
    category = Column(String(100), index=True)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

# Pydantic Models
class DataRecordBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    value: float
    category: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None

class DataRecordCreate(DataRecordBase):
    pass

class DataRecordUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    value: Optional[float] = None
    category: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None

class DataRecordResponse(DataRecordBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class DataRecordList(BaseModel):
    total: int
    items: list[DataRecordResponse]
    page: int
    page_size: int
