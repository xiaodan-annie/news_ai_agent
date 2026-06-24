# backend/api/routes.py

import json
import os
from fastapi import APIRouter
from threading import Thread
from core.pipeline import run_pipeline

router = APIRouter()
DATA_FILE = "data/news.json"

@router.post("/refresh")
def refresh():

    Thread(
        target=run_pipeline,
        daemon=True
    ).start()

    return {
        "status": "refresh started"
    }


@router.get("/news")
def news():

    if not os.path.exists(DATA_FILE):
        return {"articles": []}

    with open(DATA_FILE, "r") as f:
        return json.load(f)
