from datetime import datetime
import os
from typing import List, Optional
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column, String, Float, DateTime, select, delete as sa_delete, update as sa_update
from models.data_models import Expense
from constants import DATABASE_URL, TABLE_NAME
from uuid import uuid4

Base = declarative_base()

class ExpenseModel(Base):
    __tablename__ = TABLE_NAME
    id = Column(String, primary_key=True)
    category = Column(String)
    amount = Column(Float)
    date = Column(DateTime)
    description = Column(String)
    payer = Column(String)
    payment_method = Column(String)

class Repo:
    def __init__(self, db_url: str = DATABASE_URL):
        # Support both postgres:// and postgresql:// (Vercel uses postgres://)
        if db_url.startswith("postgres://"):
            db_url = db_url.replace("postgres://", "postgresql+asyncpg://", 1)
        elif db_url.startswith("postgresql://"):
            db_url = db_url.replace("postgresql://", "postgresql+asyncpg://", 1)
            
        self.engine = create_async_engine(db_url)
        self.async_session = sessionmaker(
            self.engine, expire_on_commit=False, class_=AsyncSession
        )

    async def init_db(self):
        """Initialize table if not exists."""
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def insert(self, expense: Expense):
        async with self.async_session() as session:
            if expense.id is None:
                expense.id = str(uuid4())
            
            db_expense = ExpenseModel(
                id=expense.id,
                category=expense.category,
                amount=expense.amount,
                date=expense.date,
                description=expense.description,
                payer=expense.payer,
                payment_method=expense.payment_method
            )
            session.add(db_expense)
            await session.commit()

    async def get(self, expense_id: str) -> Optional[Expense]:
        async with self.async_session() as session:
            result = await session.execute(select(ExpenseModel).where(ExpenseModel.id == expense_id))
            row = result.scalar_one_or_none()
            if row:
                return Expense(
                    id=row.id,
                    category=row.category,
                    amount=row.amount,
                    date=row.date,
                    description=row.description,
                    payer=row.payer,
                    payment_method=row.payment_method
                )
            return None

    async def list(self) -> List[Expense]:
        async with self.async_session() as session:
            result = await session.execute(select(ExpenseModel))
            rows = result.scalars().all()
            return [
                Expense(
                    id=row.id,
                    category=row.category,
                    amount=row.amount,
                    date=row.date,
                    description=row.description,
                    payer=row.payer,
                    payment_method=row.payment_method
                )
                for row in rows
            ]

    async def delete(self, expense_id: str) -> int:
        async with self.async_session() as session:
            result = await session.execute(sa_delete(ExpenseModel).where(ExpenseModel.id == expense_id))
            await session.commit()
            return result.rowcount

    async def update(self, expense: Expense) -> bool:
        async with self.async_session() as session:
            result = await session.execute(
                sa_update(ExpenseModel)
                .where(ExpenseModel.id == expense.id)
                .values(
                    category=expense.category,
                    amount=expense.amount,
                    date=expense.date,
                    description=expense.description,
                    payer=expense.payer,
                    payment_method=expense.payment_method
                )
            )
            await session.commit()
            return result.rowcount > 0
