from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: str


class LoginSchema(BaseModel):
    email: str
    password: str


class CampaignCreate(BaseModel):
    name: str
    budget: float
    advertiser_id: int


class AdCreate(BaseModel):
    title: str
    target_url: str
    campaign_id: int
