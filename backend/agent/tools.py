import requests, os, random, json
from typing import Dict, Optional
from models.data_models import Expense
from services.service import Service
from repos.repo import Repo
from constants import DB_NAME

repo = Repo(DB_NAME)
service = Service(repo)

async def get_expenses() -> dict:
    return await service.get_expenses()
