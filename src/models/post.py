"""Pydantic models for Post resources."""

from pydantic import Field, validator
from typing import Optional
from .base import BaseAPIModel


class Post(BaseAPIModel):
    """Model for Post resource."""
    
    id: int = Field(..., description="Post ID")
    title: str = Field(..., description="Post title")
    body: str = Field(..., description="Post content")
    userId: int = Field(..., description="ID of the user who created the post")
    
    @validator('id')
    def validate_id(cls, v: int) -> int:
        """Validate post ID is positive."""
        if v <= 0:
            raise ValueError("Post ID must be positive")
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
    
    @validator('body')
    def validate_body(cls, v: str) -> str:
        """Validate body is not empty."""
        if not v.strip():
            raise ValueError("Body cannot be empty")
        return v.strip()


class CreatePostRequest(BaseAPIModel):
    """Model for creating a new post."""
    
    title: str = Field(..., description="Post title")
    body: str = Field(..., description="Post content")
    userId: int = Field(..., description="ID of the user creating the post")
    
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
    
    @validator('body')
    def validate_body(cls, v: str) -> str:
        """Validate body is not empty."""
        if not v.strip():
            raise ValueError("Body cannot be empty")
        return v.strip()


class UpdatePostRequest(BaseAPIModel):
    """Model for updating a post."""
    
    title: Optional[str] = Field(None, description="Post title")
    body: Optional[str] = Field(None, description="Post content")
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
    
    @validator('body')
    def validate_body(cls, v: Optional[str]) -> Optional[str]:
        """Validate body is not empty if provided."""
        if v is not None and not v.strip():
            raise ValueError("Body cannot be empty")
        return v.strip() if v else v
