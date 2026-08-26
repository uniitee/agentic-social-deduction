# from pydantic import BaseModel
from dataclasses import dataclass
from typing import Optional

# In Order to store every discussion/oservation/vote as an event
@dataclass
class Event():
    round: int
    # type can be discussion, acusation, defence, vote, elimination
    type: str 
    actor: str
    target: Optional[str] = None
    message: Optional[str] = None

