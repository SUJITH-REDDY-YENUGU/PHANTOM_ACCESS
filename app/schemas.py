from pydantic import BaseModel
from datetime import datetime



from typing import Optional

class LinkCreate(BaseModel):
    content: str
    expires_in_minutes: int
    max_views: int
    password: Optional[str] = None

class LinkResponse(BaseModel):
    token: str
    expires_at: datetime
    max_views: int