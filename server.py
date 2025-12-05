from fastapi import FastAPI, APIRouter
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List
import uuid
from datetime import datetime


ROOT_DIR = Path(__file__).parent
print(f"DEBUG: ROOT_DIR is {ROOT_DIR}")
try:
    print(f"DEBUG: Contents of ROOT_DIR: {[x.name for x in ROOT_DIR.iterdir()]}")
    frontend_dir = ROOT_DIR / "frontend"
    if frontend_dir.exists():
        print(f"DEBUG: Contents of frontend_dir: {[x.name for x in frontend_dir.iterdir()]}")
        build_dir = frontend_dir / "build"
        if build_dir.exists():
             print(f"DEBUG: Contents of build_dir: {[x.name for x in build_dir.iterdir()]}")
        else:
             print("DEBUG: build_dir does not exist")
    else:
        print("DEBUG: frontend_dir does not exist")
except Exception as e:
    print(f"DEBUG: Error inspecting directories: {e}")

load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class StatusCheckCreate(BaseModel):
    client_name: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    _ = await db.status_checks.insert_one(status_obj.dict())
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]

# Include the router in the main app
app.include_router(api_router)

# Mount the frontend build directory
# Ensure this is after the API router so API routes take precedence
frontend_build_dir = ROOT_DIR / "frontend" / "build"
if frontend_build_dir.exists():
    app.mount("/", StaticFiles(directory=str(frontend_build_dir), html=True), name="frontend")
else:
    print(f"Warning: Frontend build directory not found at {frontend_build_dir}")

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
