from fastapi import FastAPI

app = FastAPI(
    title="Sports Events Management API - Test Mode",
    description="A FastAPI service for managing sports and academic events (Test mode without database)",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Health check endpoint
@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy", 
        "service": "sports-svc",
        "mode": "test",
        "message": "Database connection will be available when running with Docker Compose"
    }

@app.get("/", tags=["Root"])
def read_root():
    return {
        "message": "Sports Events Management API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

# Test endpoint
@app.get("/test", tags=["Test"])
def test_endpoint():
    return {
        "message": "API is working correctly!",
        "fastapi_version": "Working",
        "ready_for_docker": True
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
