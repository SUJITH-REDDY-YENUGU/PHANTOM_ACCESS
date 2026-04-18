from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base


class Link(Base):
    __tablename__ = "links"

    id = Column(Integer, primary_key=True, index=True)
    token = Column(String, unique=True, index=True)
    content = Column(String)
    expires_at = Column(DateTime)
    max_views = Column(Integer)
    views = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    password_hash = Column(String, nullable=True)