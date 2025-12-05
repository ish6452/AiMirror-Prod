from fastapi import FastAPI, APIRouter
from fastapi.responses import FileResponse, JSONResponse

# ... (imports)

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
