from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from routers import users, authorities
import os

app = FastAPI(
    title="Smart Civic Issue Reporting System",
    description="Backend for citizen-centric platform for reporting civic issues.",
    version="1.0.0"
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount uploads directory for serving images
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(users.router, prefix="/issues", tags=["Issues"])
app.include_router(authorities.router, prefix="/authorities", tags=["Authorities"])

@app.get("/")
async def root():
    return {"message": "Welcome to the Smart Civic Issue Reporting System API"}
