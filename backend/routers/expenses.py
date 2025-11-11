from fastapi import APIRouter, status
from typing import List
from models.data_models import Expense
from services.service import Service
from repos.repo import Repo
from constants import DB_NAME

router = APIRouter()
repo = Repo(DB_NAME)
service = Service(repo)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_expense(expense: Expense):
    """Create a new expense record"""
    return await service.create_expense(expense)

@router.put("/{expense_id}", status_code=status.HTTP_200_OK)
async def update_expense(expense_id: str, expense: Expense):
    """Update an existing expense record"""
    return await service.update_expense(expense_id, expense)

@router.delete("/{expense_id}", status_code=status.HTTP_200_OK)
async def delete_expense(expense_id: str):
    """Delete an expense record"""
    return await service.delete_expense(expense_id)

from typing import List, Optional

@router.get("/", response_model=List[Expense])
async def get_expenses():
    """Retrieve all expense records"""
    return await service.get_expenses()
