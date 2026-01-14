from fastapi import FastAPI
from app.models import tasks
from app.database import engine
from app.routes import task
tasks.Base.metadata.create_all(bind=engine)


app = FastAPI()

app.include_router(task.router)