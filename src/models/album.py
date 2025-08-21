"""Pydantic models for Album resources."""

from pydantic import Field, validator
from typing import Optional
from .base import BaseAPIModel


class Album(BaseAPIModel):
    """Model for Album resource."""
    
    id: int = Field(..., description="Album ID")
    title: str = Field(..., description="Album title")
    userId: int = Field(..., description="ID of the user who owns the album")
    
    @validator('id')
    def validate_id(cls, v: int) -> int:
        """Validate album ID is positive."""
        if v <= 0:
            raise ValueError("Album ID must be positive")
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


class CreateAlbumRequest(BaseAPIModel):
    """Model for creating a new album."""
    
    title: str = Field(..., description="Album title")
    userId: int = Field(..., description="ID of the user creating the album")
    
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


class UpdateAlbumRequest(BaseAPIModel):
    """Model for updating an album."""
    
    title: Optional[str] = Field(None, description="Album title")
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
