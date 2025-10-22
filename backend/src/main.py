from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.health import router as health_router
from src.api.bot import router as bot_router
from src.api.alphas import router as alphas_router

app = FastAPI(
    title="Trading Bot Backend",
    description="FastAPI backend service for trading bot platform",
    version="0.1.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health_router, tags=["Health"])
app.include_router(bot_router)
app.include_router(alphas_router)

@app.get("/")
async def root():
    return {"message": "Trading Bot Backend API", "status": "running"}
