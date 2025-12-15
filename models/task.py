from typing import List, Dict, Any
from enum import Enum
from pydantic import BaseModel

class TaskType(Enum):
    RESEARCH = "research"
    ANALYSIS = "analysis"
    MEMORY_RETRIEVAL = "memory_retrieval"
    SYNTHESIS = "synthesis"

class Task(BaseModel):
    id: str
    type: TaskType
    description: str
    dependencies: List[str] = []
    status: str = "pending"
    result: Any = None
    assigned_agent: str = None