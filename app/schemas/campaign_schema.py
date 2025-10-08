from pydantic import BaseModel
from datetime import datetime
from typing import Generic, TypeVar

T = TypeVar("T")

class Response(BaseModel, Generic[T]):
    data: T

class CreateCampaign(BaseModel):
    name: str
    due_date: datetime | None = None
