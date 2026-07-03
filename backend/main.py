from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import bookings

# ---> Uvicorn specifically looks for this exact 'app' variable below <---
app = FastAPI(
    title="Exclusives PH - Backend API Engine",
    description="Asynchronous backend managing admissions, pricing, and Supabase integration.",
    version="1.0.0"
)

# Permit frontend domains (adjust origins for strict production deployment)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(bookings.router)


@app.get("/")
async def root_ping():
    return {
        "status": "online",
        "service": "Exclusives PH API Engine",
        "version": "1.0.0"
    }