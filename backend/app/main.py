
from fastapi import FastAPI

app = FastAPI(
    title="WorkFlowX API",
    description="AI-Powered Enterprise Project Management System",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to WorkFlowX API",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }
