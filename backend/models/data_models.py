from typing import List, Optional
from pydantic import BaseModel, ConfigDict
from datetime import datetime

class Expense(BaseModel):
    model_config = ConfigDict(json_encoders={datetime: lambda dt: dt.isoformat()})
    id: Optional[str] = None
    category: str
    amount: float
    date: datetime
    description: Optional[str] = None
    payer: Optional[str] = None
    payment_method: Optional[str] = None




