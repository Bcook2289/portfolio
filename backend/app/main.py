from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.dependencies import get_db
from app.api.routes.projects import router as projects_router

app = FastAPI(
    title="Portfolio API",
    description="API for the portfolio and case study platform.",
    version="0.1.0",
    debug=settings.debug
)


app.include_router(projects_router)

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/health/database")
def database_health_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}
