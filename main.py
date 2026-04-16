from fastapi import FastAPI
from api.routes import router
import uvicorn

# Initialize the FastAPI application with metadata for auto-generated docs
app = FastAPI(
    title="Aviara Labs - AI Automation Backend",
    description="Production-grade API for Lead Enrichment and Intent Classification.",
    version="1.0.0"
)

# Include the routing module
app.include_router(router)

@app.get("/", tags=["Health Check"])
async def health_check():
    """Simple health check endpoint to verify the service is running."""
    return {"status": "healthy", "service": "Aviara Automation Engine"}

if __name__ == "__main__":
    # Run the server on standard port 8000
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)