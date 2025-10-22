from fastapi import FastAPI
from src.api.health import router as health_router
from src.api.status import router as status_router
from src.api.config import router as config_router

app = FastAPI(
    title="Bot Alphas Service",
    description="Trading alphas service with independent API and data persistence",
    version="0.1.0",
)

# Include routers
app.include_router(health_router, tags=["Health"])
app.include_router(status_router)
app.include_router(config_router)

@app.get("/")
async def root():
    return {"message": "Bot Alphas Service", "service": "bot_alphas", "status": "running"}
