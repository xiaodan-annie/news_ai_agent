# backend/app.py
import threading

from fastapi import FastAPI

from api.routes import router
from core.scheduler import scheduler
from core.pipeline import run_pipeline
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.on_event("startup")
async def startup():

    threading.Thread(
        target=run_pipeline,
        daemon=True
    ).start()

    threading.Thread(
        target=scheduler,
        daemon=True
    ).start()