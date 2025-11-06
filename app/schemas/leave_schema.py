from pydantic import BaseModel
from datetime import date

class LeaveCreate(BaseModel):
    start: date
    end: date
    reason: str
