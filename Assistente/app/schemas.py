from pydantic import BaseModel
from typing import List, Literal


class JournalRequest(BaseModel):
    text: str


class JournalAnalysis(BaseModel):
    emotions: List[str]
    themes: List[str]
    intensity: Literal["baixa", "média", "alta"]
    summary: str
    follow_up_question: str


class JournalResponse(BaseModel):
    analysis: JournalAnalysis
