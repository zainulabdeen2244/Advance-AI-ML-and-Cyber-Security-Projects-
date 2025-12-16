from pydantic import BaseModel
from typing import List

class AIRequest(BaseModel):
    prompt: str

class ToolRequest(BaseModel):
    tool: str
    target: str

class LogEntry(BaseModel):
    type: str
    text: str

class ToolResponse(BaseModel):
    logs: List[LogEntry]
    vulnerabilities: list
    stats: dict
