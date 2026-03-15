from __future__ import annotations

from pydantic import BaseModel


class SearchResponse(BaseModel):
    matters: list[dict]
    documents: list[dict]
