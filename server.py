from fastapi import FastAPI, APIRouter
from fastapi.responses import FileResponse, JSONResponse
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

# Define ROOT_DIR first
ROOT_DIR = Path(__file__).parent
env_path = ROOT_DIR / '.env'
print(f"Loading env from {env_path}, exists: {env_path.exists()}")
print(f"ROOT_DIR contents: {[p.name for p in ROOT_DIR.iterdir()]}")
load_dotenv(env_path)

# MongoDB connection
mongo_url = os.environ.get('MONGO_URL', "mongodb://localhost:27017")
client = AsyncIOMotorClient(mongo_url)
db_name = os.environ.get('DB_NAME', "test_database")
db = client[db_name]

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
# Check for 'static' (production) first, then 'build' (local)
if (ROOT_DIR / "static").exists():
    frontend_build_dir = ROOT_DIR / "static"
else:
    frontend_build_dir = ROOT_DIR / "build"

if frontend_build_dir.exists():
    app.mount("/", StaticFiles(directory=str(frontend_build_dir), html=True), name="frontend")
else:
    print(f"Warning: Frontend build directory not found at {frontend_build_dir}")

# SPA Catch-all route
@app.exception_handler(404)
async def custom_404_handler(request, __):
    if frontend_build_dir.exists():
        frontend_index = frontend_build_dir / "index.html"
        if frontend_index.exists():
            return FileResponse(frontend_index)
    return JSONResponse(content={"error": "Frontend not found"}, status_code=404)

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
