from contextlib import asynccontextmanager
from fastapi import FastAPI
from datetime import datetime, timezone
from sqlmodel import Session, select

from app.core.config import create_db_and_tables, engine
from app.models.campaign_model import Campaign
from app.routers import campaign_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    with Session(engine) as session:
        if not session.exec(select(Campaign)).first():
            session.add_all([
                Campaign(name="Summer Lunch", due_date=datetime.now(timezone.utc)),
                Campaign(name="Black Friday", due_date=datetime.now(timezone.utc)),
            ])
            session.commit()
    yield

app = FastAPI(root_path="/api/v1", lifespan=lifespan)
app.include_router(campaign_router.router)

@app.get("/", summary="Root endpoint")
async def root():
    return {"message": "Hello, world!"}
