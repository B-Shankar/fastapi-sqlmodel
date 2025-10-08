from sqlmodel import select
from fastapi import HTTPException
from app.models.campaign_model import Campaign
from app.core.database import SessionDep

"""
Campaigns
 - campaign_id
 - name
 - due_date
 - created_at 
"""
def get_all_campaigns(session: SessionDep):
    return session.exec(select(Campaign)).all()

def get_campaign_by_id(session: SessionDep, campaign_id: int):
    data = session.get(Campaign, campaign_id)
    if not data:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return data

def create_campaign(session: SessionDep, campaign: Campaign):
    session.add(campaign)
    session.commit()
    session.refresh(campaign)
    return campaign

def update_campaign(session: SessionDep, campaign_id: int, new_data: dict):
    data = session.get(Campaign, campaign_id)
    if not data:
        raise HTTPException(status_code=404, detail="Campaign not found")
    for key, value in new_data.items():
        setattr(data, key, value)
    session.add(data)
    session.commit()
    session.refresh(data)
    return data

def delete_campaign(session: SessionDep, campaign_id: int):
    data = session.get(Campaign, campaign_id)
    if not data:
        raise HTTPException(status_code=404, detail="Campaign not found")
    session.delete(data)
    session.commit()
