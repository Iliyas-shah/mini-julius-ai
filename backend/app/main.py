from fastapi import FastAPI 
from app.api import health, slack
app = FastAPI(
    title="Mini Julius.AI Backend",
    version="1.0.0"
)

app.include_router(health.router,prefix="/health",tags=["health"])
app.include_router(slack.router,prefix="/slack",tags=["slack"])