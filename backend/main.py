"""
Tag-based code snippet manager
"""

from fastapi import FastAPI
import import json
import datetime
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="snippet-manager", description="Tag-based code snippet manager")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "snippet-manager"}


@app.get("/api/info")
async def info():
    return {"name": "snippet-manager", "description": "Tag-based code snippet manager"}
