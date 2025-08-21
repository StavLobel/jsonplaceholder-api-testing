"""Pydantic models for Todo resources."""

from pydantic import Field, validator
from typing import Optional
from .base import BaseAPIModel


class Todo(BaseAPIModel):
    """Model for Todo resource."""
    
    id: int = Field(..., description="Todo ID")
    title: str = Field(..., description="Todo title")
    completed: bool = Field(..., description="Whether the todo is completed")
    userId: int = Field(..., description="ID of the user who owns the todo")
    
    @validator('id')
    def validate_id(cls, v: int) -> int:
        """Validate todo ID is positive."""
        if v <= 0:
            raise ValueError("Todo ID must be positive")
        return v
    
    @validator('userId')
    def validate_user_id(cls, v: int) -> int:
        """Validate user ID is positive."""
        if v <= 0:
            raise ValueError("User ID must be positive")
        return v
    
    @validator('title')
    def validate_title(cls, v: str) -> str:
        """Validate title is not empty."""
        if not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip()


class CreateTodoRequest(BaseAPIModel):
    """Model for creating a new todo."""
    
    title: str = Field(..., description="Todo title")
    completed: bool = Field(False, description="Whether the todo is completed")
    userId: int = Field(..., description="ID of the user creating the todo")
    
    @validator('userId')
    def validate_user_id(cls, v: int) -> int:
        """Validate user ID is positive."""
        if v <= 0:
            raise ValueError("User ID must be positive")
        return v
    
    @validator('title')
    def validate_title(cls, v: str) -> str:
        """Validate title is not empty."""
        if not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip()


class UpdateTodoRequest(BaseAPIModel):
    """Model for updating a todo."""
    
    title: Optional[str] = Field(None, description="Todo title")
    completed: Optional[bool] = Field(None, description="Whether the todo is completed")
    userId: Optional[int] = Field(None, description="ID of the user")
    
    @validator('userId')
    def validate_user_id(cls, v: Optional[int]) -> Optional[int]:
        """Validate user ID is positive if provided."""
        if v is not None and v <= 0:
            raise ValueError("User ID must be positive")
        return v
    
    @validator('title')
    def validate_title(cls, v: Optional[str]) -> Optional[str]:
        """Validate title is not empty if provided."""
        if v is not None and not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip() if v else v
