from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Depends
from datetime import datetime, timezone
from typing import Annotated, Generic, TypeVar

from pydantic import BaseModel
from sqlalchemy import create_engine
from sqlmodel import SQLModel, Session, Field, select

# --- Campaign Model ---
class Campaign(SQLModel, table = True):
    campaign_id: int | None = Field(default = None, primary_key = True)
    name: str = Field(index = True)
    due_date: datetime | None = Field(default = None, index = True)
    created_at: datetime = Field(default_factory = lambda: datetime.now(timezone.utc), nullable = False, index = True)

class CreateCampaign(BaseModel):
    name: str
    due_date: datetime | None = None

# --- Campaign Response Model ---
T = TypeVar("T")
class Response(BaseModel, Generic[T]):
    data: T

# --- Database setup ---
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

# --- Lifespan (startup event) ---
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

@app.get(path="/", summary="Sample endpoint")
async def root():
    return {"message": "Hello, world!"}

"""
Campaigns
 - campaign_id
 - name
 - due_date
 - created_at 
"""

@app.get("/campaigns", response_model=Response[list[Campaign]], summary="Get all campaigns",)
async def read_campaigns(session: SessionDep):
    data = session.exec(select(Campaign)).all() # For retrieving all records
    return {"data": data}

@app.get("/campaigns/{id}", response_model=Response[Campaign], summary="Get a campaign by ID")
async def read_campaign(id: int, session: SessionDep):
    data = session.get(Campaign, id) # For retrieving a single record by primary key
    if not data:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return {"data": data}

@app.post("/campaign", status_code=201, response_model=Response[Campaign], summary="Create a new campaign")
async def create_campaign(campaign: CreateCampaign, session: SessionDep):
    db_campaign = Campaign.model_validate(campaign)
    session.add(db_campaign)
    session.commit()
    session.refresh(db_campaign)
    return {"data": db_campaign}

@app.put("/campaign/{id}", response_model=Response[Campaign], summary="Update a campaign by ID")
async def update_campaign(campaign_id: int, campaign: CreateCampaign, session: SessionDep):
    data = session.get(Campaign, campaign_id)
    if not data:
        raise HTTPException(status_code=404, detail = "Campaign not found")
    data.name = campaign.name
    data.due_date = campaign.due_date
    session.add(data)
    session.commit()
    session.refresh(data)
    return  {"data": data}

@app.delete("/campaign/{id}", status_code=204, summary="Delete a campaign by ID")
async def delete_campaign(campaign_id: int, session: SessionDep):
    data = session.get(Campaign, campaign_id)
    if not data:
        raise HTTPException(status_code=404, detail = "Campaign not found")

    session.delete(data)
    session.commit()