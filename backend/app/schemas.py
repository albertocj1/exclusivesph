from datetime import datetime
from enum import Enum
from typing import Any, Dict, Optional
from pydantic import BaseModel, EmailStr, Field


class PackageType(str, Enum):
    GA = "General Admission"
    VIP = "VIP Cockpit Lounge"
    VVIP = "VVIP Main Cabin Table"


class BookingStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"


class BookingCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    instagram: str = Field(..., min_length=1, max_length=50)
    package_type: PackageType
    guest_count: int = Field(..., ge=1, le=8)


class BookingUpdateStatus(BaseModel):
    status: BookingStatus


class BookingResponse(BaseModel):
    id: str
    created_at: datetime
    full_name: str
    email: EmailStr
    phone: str
    instagram: str
    package_type: str
    guest_count: int
    total_amount: float
    status: str
    ticket_code: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True