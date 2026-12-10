from pydantic import BaseModel, ConfigDict, Field

class OutpassStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

class Outpass(BaseModel):
    reason:str = Field(...,min_length=5, max_lenght = 255)
    dat


