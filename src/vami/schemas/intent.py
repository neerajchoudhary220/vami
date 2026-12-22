from typing import Literal
from pydantic import BaseModel

class IntentResponse(BaseModel):
    intent:Literal[
        "remember",
        "recall",
        "chat"
    ]
    content:str