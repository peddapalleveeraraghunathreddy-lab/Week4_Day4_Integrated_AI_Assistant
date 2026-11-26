
from pydantic import BaseModel, Field
from typing import Literal


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    session_id: str = Field(..., min_length=1)
    customer_id: int | None = Field(default=None, gt=0)


class ChatResponse(BaseModel):
    answer: str
    sources: list[dict] = Field(default_factory=list)


class DraftEmailRequest(BaseModel):
    session_id: str = Field(..., min_length=1)
    tone: Literal["formal", "friendly"] = "formal"


class DraftEmailResponse(BaseModel):
    subject: str
    body: str
