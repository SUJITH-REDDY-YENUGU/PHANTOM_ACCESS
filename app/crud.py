from sqlalchemy.orm import Session
from app import models


def create_link(db, token, content, expires_at, max_views, password_hash=None):
    db_link = models.Link(
        token=token,
        content=content,
        expires_at=expires_at,
        max_views=max_views,
        password_hash=password_hash
    )
    db.add(db_link)
    db.commit()
    db.refresh(db_link)
    return db_link

def get_link_by_token(db, token: str):
    return db.query(models.Link).filter(models.Link.token == token).first()

def delete_link(db, link):
    db.delete(link)
    db.commit()