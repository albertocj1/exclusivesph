from typing import List
from fastapi import APIRouter, HTTPException, status
from app.database import supabase
from app.schemas import BookingCreate, BookingResponse, BookingUpdateStatus

# ---> This is the exact 'router' variable Uvicorn is looking for <---
router = APIRouter(prefix="/api/v1/bookings", tags=["Yacht Party Bookings"])

PRICING_CATALOG = {
    "General Admission": 5000.00,
    "VIP Cockpit Lounge": 45000.00,
    "VVIP Main Cabin Table": 75000.00
}


@router.post("/initiate", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
async def initiate_reservation(booking: BookingCreate):
    base_cost = PRICING_CATALOG.get(booking.package_type.value)
    if not base_cost:
        raise HTTPException(status_code=400, detail="Invalid package selection.")

    if booking.package_type.value == "General Admission":
        calculated_total = base_cost * booking.guest_count
    else:
        calculated_total = base_cost

    db_payload = {
        "full_name": booking.full_name,
        "email": booking.email,
        "phone": booking.phone,
        "instagram": booking.instagram,
        "package_type": booking.package_type.value,
        "guest_count": booking.guest_count,
        "total_amount": calculated_total,
        "status": "pending"
    }

    try:
        response = supabase.table("bookings").insert(db_payload).execute()
        if not response.data:
            raise HTTPException(status_code=500, detail="Failed to create booking record.")
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database exception: {str(e)}")


@router.patch("/{booking_id}/status", response_model=BookingResponse)
async def alter_booking_status(booking_id: str, payload: BookingUpdateStatus):
    try:
        response = (
            supabase.table("bookings")
            .update({"status": payload.status.value})
            .eq("id", booking_id)
            .execute()
        )
        if not response.data:
            raise HTTPException(status_code=404, detail="Target reservation not found.")
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Status update error: {str(e)}")


@router.get("/verify/{ticket_code}", response_model=BookingResponse)
async def verify_boarding_pass(ticket_code: str):
    try:
        response = (
            supabase.table("bookings")
            .select("*")
            .eq("ticket_code", ticket_code)
            .execute()
        )
        if not response.data:
            raise HTTPException(status_code=404, detail="Invalid boarding pass code.")
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Verification query failed: {str(e)}")


@router.get("/all", response_model=List[BookingResponse])
async def get_all_bookings():
    try:
        response = (
            supabase.table("bookings")
            .select("*")
            .order("created_at", descending=True)
            .execute()
        )
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch records: {str(e)}")