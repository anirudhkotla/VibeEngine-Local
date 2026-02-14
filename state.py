from typing import TypedDict, List, Dict
from pydantic import BaseModel, Field

class FileSystem(BaseModel):
    files: Dict[str, str] = Field(default_factory=dict)

class AgentState(TypedDict):
    prompt: str
    project_name: str
    project_path: str
    srs: str
    plan: List[str]
    current_file: str
    workspace: FileSystem
    retry_count: int
    feedback: str
    dependencies: List[str]  # Track libraries like 'flask', 'requests'
    is_complete: bool