from fastapi import FastAPI
from app.database import engine
from app import models
from app.routes import link

from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from fastapi.responses import JSONResponse

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="PhantomAccess API")

# 🔥 Rate limiter setup
from app.limiter import limiter

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request, exc):
    return JSONResponse(
        status_code=429,
        content={"detail": "Too many requests, slow down"}
    )

app.include_router(link.router, prefix="/link", tags=["Links"])


@app.get("/")
def root():
    return {"message": "PhantomAccess running 🚀"}