from sqlalchemy import Column, Integer, String, Float, ForeignKey
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)
    role = Column(String)


class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    budget = Column(Float)
    status = Column(String, default="pending")
    advertiser_id = Column(Integer, ForeignKey("users.id"))


class Ad(Base):
    __tablename__ = "ads"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    image_url = Column(String)
    target_url = Column(String)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))


class PublisherApp(Base):
    __tablename__ = "publisher_apps"

    id = Column(Integer, primary_key=True)
    app_name = Column(String)
    publisher_id = Column(Integer, ForeignKey("users.id"))
