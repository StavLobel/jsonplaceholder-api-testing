"""Pydantic models for Photo resources."""

from pydantic import Field, validator, HttpUrl
from typing import Optional
from .base import BaseAPIModel


class Photo(BaseAPIModel):
    """Model for Photo resource."""
    
    id: int = Field(..., description="Photo ID")
    title: str = Field(..., description="Photo title")
    url: HttpUrl = Field(..., description="Photo URL")
    thumbnailUrl: HttpUrl = Field(..., description="Thumbnail URL")
    albumId: int = Field(..., description="ID of the album this photo belongs to")
    
    @validator('id')
    def validate_id(cls, v: int) -> int:
        """Validate photo ID is positive."""
        if v <= 0:
            raise ValueError("Photo ID must be positive")
        return v
    
    @validator('albumId')
    def validate_album_id(cls, v: int) -> int:
        """Validate album ID is positive."""
        if v <= 0:
            raise ValueError("Album ID must be positive")
        return v
    
    @validator('title')
    def validate_title(cls, v: str) -> str:
        """Validate title is not empty."""
        if not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip()


class CreatePhotoRequest(BaseAPIModel):
    """Model for creating a new photo."""
    
    title: str = Field(..., description="Photo title")
    url: HttpUrl = Field(..., description="Photo URL")
    thumbnailUrl: HttpUrl = Field(..., description="Thumbnail URL")
    albumId: int = Field(..., description="ID of the album")
    
    @validator('albumId')
    def validate_album_id(cls, v: int) -> int:
        """Validate album ID is positive."""
        if v <= 0:
            raise ValueError("Album ID must be positive")
        return v
    
    @validator('title')
    def validate_title(cls, v: str) -> str:
        """Validate title is not empty."""
        if not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip()


class UpdatePhotoRequest(BaseAPIModel):
    """Model for updating a photo."""
    
    title: Optional[str] = Field(None, description="Photo title")
    url: Optional[HttpUrl] = Field(None, description="Photo URL")
    thumbnailUrl: Optional[HttpUrl] = Field(None, description="Thumbnail URL")
    albumId: Optional[int] = Field(None, description="ID of the album")
    
    @validator('albumId')
    def validate_album_id(cls, v: Optional[int]) -> Optional[int]:
        """Validate album ID is positive if provided."""
        if v is not None and v <= 0:
            raise ValueError("Album ID must be positive")
        return v
    
    @validator('title')
    def validate_title(cls, v: Optional[str]) -> Optional[str]:
        """Validate title is not empty if provided."""
        if v is not None and not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip() if v else v
