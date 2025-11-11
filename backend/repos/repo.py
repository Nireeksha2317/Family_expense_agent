from datetime import datetime
import aiosqlite
from typing import List, Optional
from models.data_models import Expense
from constants import DB_NAME, TABLE_NAME
from uuid import uuid4

class Repo:
    def __init__(self, db_path: str = DB_NAME):
        self.db_path = db_path

    async def init_db(self):
        """Initialize table if not exists."""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(f"""
                CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                    id TEXT PRIMARY KEY,
                    category TEXT,
                    amount REAL,
                    date TEXT,
                    description TEXT,
                    payer TEXT,
                    payment_method TEXT
                )
            """)
            await db.commit()

    async def insert(self, expense: Expense):
        async with aiosqlite.connect(self.db_path) as db:
            if expense.id is None:
                expense.id = str(uuid4())
            await db.execute(f"""
                INSERT INTO {TABLE_NAME} (id, category, amount, date, description, payer, payment_method)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                expense.id,
                expense.category,
                expense.amount,
                expense.date.isoformat(),
                expense.description,
                expense.payer,
                expense.payment_method
            ))
            await db.commit()

    async def get(self, expense_id: str) -> Optional[Expense]:
        query = f"""
            SELECT id, category, amount, date, description, payer, payment_method
            FROM {TABLE_NAME} WHERE id = ?
        """
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(query, (expense_id,))
            row = await cursor.fetchone()
            if row:
                return Expense(
                    id=row[0],
                    category=row[1],
                    amount=row[2],
                    date=datetime.fromisoformat(row[3]),
                    description=row[4],
                    payer=row[5],
                    payment_method=row[6],
                )
            return None


    async def list(self) -> List[Expense]:
        async with aiosqlite.connect(self.db_path) as db:
            query = f"SELECT id, category, amount, date, description, payer, payment_method FROM {TABLE_NAME}"
            
            cursor = await db.execute(query)
            rows = await cursor.fetchall()
            return [
                Expense(
                    id=row[0],
                    category=row[1],
                    amount=row[2],
                    date=datetime.fromisoformat(row[3]),
                    description=row[4],
                    payer=row[5],
                    payment_method=row[6],
                )
                for row in rows
            ]


    async def delete(self, expense_id: str) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"DELETE FROM {TABLE_NAME} WHERE id = ?", (expense_id,))
            await db.commit()
            return cursor.rowcount

    async def update(self, expense: Expense) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                UPDATE {TABLE_NAME}
                SET category = ?, amount = ?, date = ?, description = ?, payer = ?, payment_method = ?
                WHERE id = ?
            """, (
                expense.category,
                expense.amount,
                expense.date.isoformat(),
                expense.description,
                expense.payer,
                expense.payment_method,
                expense.id
            ))
            await db.commit()
            return cursor.rowcount > 0
