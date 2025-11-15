from fastapi import FastAPI
from app.core.config import settings
import asyncio
from app.bot.handlers import start_bot, router as bot_router

app = FastAPI(title="Quran Learning Bot API")

@app.on_event("startup")
async def startup_event():
    # Start the bot polling in the background
    asyncio.create_task(start_bot())

@app.get("/health")
def health():
    return {"status": "ok"}
