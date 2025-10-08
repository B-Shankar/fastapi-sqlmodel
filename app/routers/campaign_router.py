from fastapi import APIRouter
from datetime import datetime
from app.models.campaign_model import Campaign
from app.schemas.campaign_schema import CreateCampaign, Response
from app.core.database import SessionDep
from app.api import campaigns_api

router = APIRouter(prefix="/campaigns", tags=["Campaigns"])

@router.get("/", response_model=Response[list[Campaign]], summary="Get all campaigns")
async def read_campaigns(session: SessionDep):
    data = campaigns_api.get_all_campaigns(session)
    return {"data": data}

@router.get("/{campaign_id}", response_model=Response[Campaign], summary="Get a campaign by ID")
async def read_campaign(campaign_id: int, session: SessionDep):
    data = campaigns_api.get_campaign_by_id(session, campaign_id)
    return {"data": data}

@router.post("/", response_model=Response[Campaign], status_code=201, summary="Create a new campaign")
async def create_campaign(campaign: CreateCampaign, session: SessionDep):
    new_campaign = Campaign.model_validate(campaign)
    data = campaigns_api.create_campaign(session, new_campaign)
    return {"data": data}

@router.put("/{campaign_id}", response_model=Response[Campaign], summary="Update a campaign by ID")
async def update_campaign(campaign_id: int, campaign: CreateCampaign, session: SessionDep):
    data = campaigns_api.update_campaign(session, campaign_id, campaign.model_dump())
    return {"data": data}

@router.delete("/{campaign_id}", status_code=204, summary="Delete a campaign by ID")
async def delete_campaign(campaign_id: int, session: SessionDep):
    campaigns_api.delete_campaign(session, campaign_id)
