from fastapi import APIRouter, Depends, Request, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app import schemas, crud, utils
from app.limiter import limiter   #  IMPORT SAME INSTANCE

router = APIRouter()


# CREATE LINK
@router.post("/create", response_model=schemas.LinkResponse)
@limiter.limit("5/minute")
def create_link(request: Request, link: schemas.LinkCreate, db: Session = Depends(get_db)):

    token = utils.generate_token()
    expires_at = utils.calculate_expiration(link.expires_in_minutes)

    password_hash = None
    if link.password:
        password_hash = utils.hash_password(link.password)

    db_link = crud.create_link(
        db=db,
        token=token,
        content=link.content,
        expires_at=expires_at,
        max_views=link.max_views,
        password_hash=password_hash
    )

    return db_link



from typing import Optional

@router.get("/access/{token}")
@limiter.limit("10/minute")
def access_link(
    request: Request,
    token: str,
    password: Optional[str] = None,
    db: Session = Depends(get_db)
):
    db_link = crud.get_link_by_token(db, token)

    if not db_link:
        raise HTTPException(status_code=404, detail="Invalid link")

    #  PASSWORD CHECK
    if db_link.password_hash:
        if not password:
            raise HTTPException(status_code=401, detail="Password required")

        if not utils.verify_password(password, db_link.password_hash):
            raise HTTPException(status_code=403, detail="Incorrect password")

    # (rest of your expiry + view logic stays same)