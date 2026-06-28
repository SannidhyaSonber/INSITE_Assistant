from fastapi import FastAPI
from app.routers import health

app = FastAPI(
    title="Project Insite API",
    version="1.0.0"
)

app.include_router(
    health.router,
    prefix="/health",
    tags=["Health"]
)

@app.get("/")
def root():
    return {
        "message": "Project Insite Backend Running"
    }