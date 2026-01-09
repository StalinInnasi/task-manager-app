"""
Pydantic Schemas (DTOs)
Similar to: DTOs (Data Transfer Objects) in NestJS like CreateTaskDto, TaskResponseDto
"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


# Request DTO: Create Task
# Similar to: CreateTaskDto in NestJS with class-validator decorators
class TaskCreate(BaseModel):
    """Schema for creating a new task"""
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    status: str = Field(default="pending")


# Request DTO: Update Task
# Similar to: UpdateTaskDto in NestJS (partial update)
class TaskUpdate(BaseModel):
    """Schema for updating a task (partial update allowed)"""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    status: Optional[str] = None


# Response DTO: Task
# Similar to: Response DTO or Entity serialization in NestJS
class TaskResponse(BaseModel):
    """Schema for task responses (returned to client)"""
    id: int
    title: str
    description: Optional[str]
    status: str
    created_at: datetime
    updated_at: datetime

    # Allows Pydantic to work with SQLAlchemy models
    # Similar to: class-transformer in NestJS
    class Config:
        from_attributes = True  # Previously: orm_mode = True
