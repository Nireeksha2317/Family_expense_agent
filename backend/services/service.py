from typing import List, Optional
from fastapi import HTTPException
from models.data_models import Expense
from repos.repo import Repo

class Service:
    def __init__(self, repo: Repo):
        self.repo = repo

    async def create_expense(self, expense: Expense):
        await self.repo.init_db()
        if isinstance(expense, dict):
            expense = Expense(**expense)
        await self.repo.insert(expense)
        return expense

    async def get_expenses(self) -> List[Expense]:
        await self.repo.init_db()
        return await self.repo.list()

    async def update_expense(self, expense_id: str, expense: Expense) -> Expense:
        await self.repo.init_db()
        if isinstance(expense, dict):
            expense = Expense(**expense)
        expense.id = expense_id
        updated = await self.repo.update(expense)
        if not updated:
            raise HTTPException(status_code=404, detail="Expense not found to update")
        return expense

    async def delete_expense(self, expense_id: str):
        await self.repo.init_db()
        deleted_count = await self.repo.delete(expense_id)
        if deleted_count == 0:
            raise HTTPException(status_code=404, detail="Expense not found to delete")
        return {"message": f"Expense with id {expense_id} deleted successfully"}
