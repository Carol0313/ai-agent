from typing import Literal

from pydantic import BaseModel, Field


class FeedbackExtract(BaseModel):
    sentiment: Literal["positive", "neutral", "negative"]
    topics: list[str] = Field(min_length=1)
    action_needed: bool
    summary: str = Field(min_length=4, max_length=80)
