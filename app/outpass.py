from pydantic import BaseModel, ConfigDict, Field
from enum import Enum
from datetime import datetime, timezone

class Status(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

class Outpass(BaseModel):
    reason:str = Field(...,min_length=5, max_lenght = 255)
    out_time: datetime
    id:str = Field(...,min_length=5, max_lenght=15)
    course:str = Field(..., min_length=3, max_length=10)
    inside_time:datetime
    hod:Status
    mentor:Status
    approval:Status     


