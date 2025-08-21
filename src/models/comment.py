"""Pydantic models for Comment resources."""

from pydantic import Field, validator, EmailStr
from typing import Optional
from .base import BaseAPIModel


class Comment(BaseAPIModel):
    """Model for Comment resource."""
    
    id: int = Field(..., description="Comment ID")
    name: str = Field(..., description="Comment name/title")
    email: EmailStr = Field(..., description="Commenter's email")
    body: str = Field(..., description="Comment content")
    postId: int = Field(..., description="ID of the post this comment belongs to")
    
    @validator('id')
    def validate_id(cls, v: int) -> int:
        """Validate comment ID is positive."""
        if v <= 0:
            raise ValueError("Comment ID must be positive")
        return v
    
    @validator('postId')
    def validate_post_id(cls, v: int) -> int:
        """Validate post ID is positive."""
        if v <= 0:
            raise ValueError("Post ID must be positive")
        return v
    
    @validator('name')
    def validate_name(cls, v: str) -> str:
        """Validate name is not empty."""
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip()
    
    @validator('body')
    def validate_body(cls, v: str) -> str:
        """Validate body is not empty."""
        if not v.strip():
            raise ValueError("Body cannot be empty")
        return v.strip()


class CreateCommentRequest(BaseAPIModel):
    """Model for creating a new comment."""
    
    name: str = Field(..., description="Comment name/title")
    email: EmailStr = Field(..., description="Commenter's email")
    body: str = Field(..., description="Comment content")
    postId: int = Field(..., description="ID of the post")
    
    @validator('postId')
    def validate_post_id(cls, v: int) -> int:
        """Validate post ID is positive."""
        if v <= 0:
            raise ValueError("Post ID must be positive")
        return v
    
    @validator('name')
    def validate_name(cls, v: str) -> str:
        """Validate name is not empty."""
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip()
    
    @validator('body')
    def validate_body(cls, v: str) -> str:
        """Validate body is not empty."""
        if not v.strip():
            raise ValueError("Body cannot be empty")
        return v.strip()


class UpdateCommentRequest(BaseAPIModel):
    """Model for updating a comment."""
    
    name: Optional[str] = Field(None, description="Comment name/title")
    email: Optional[EmailStr] = Field(None, description="Commenter's email")
    body: Optional[str] = Field(None, description="Comment content")
    postId: Optional[int] = Field(None, description="ID of the post")
    
    @validator('postId')
    def validate_post_id(cls, v: Optional[int]) -> Optional[int]:
        """Validate post ID is positive if provided."""
        if v is not None and v <= 0:
            raise ValueError("Post ID must be positive")
        return v
    
    @validator('name')
    def validate_name(cls, v: Optional[str]) -> Optional[str]:
        """Validate name is not empty if provided."""
        if v is not None and not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip() if v else v
    
    @validator('body')
    def validate_body(cls, v: Optional[str]) -> Optional[str]:
        """Validate body is not empty if provided."""
        if v is not None and not v.strip():
            raise ValueError("Body cannot be empty")
        return v.strip() if v else v
