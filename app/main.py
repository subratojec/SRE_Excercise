from fastapi import FastAPI
import logging
from app.core.logging import setup_logging
from app.routers import students

setup_logging()
logger = logging.getLogger(__name__)
app = FastAPI(title="Student API")

app.include_router(
    students.router,
    prefix="/api/v1/students",
    tags=["Students"]
)

@app.get("/healthcheck")
def healthcheck():
    return {"status": "ok"}