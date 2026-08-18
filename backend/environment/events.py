from pydantic import BaseModel
from typing import Optional

class Event(BaseModel):
    round: int
    type: str
    actor: str
    target: Optional[str] = None
    message: Optional[str] = None

