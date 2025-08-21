"""Pydantic models for User resources."""

from pydantic import Field, validator, EmailStr
from typing import Optional
from .base import BaseAPIModel


class Address(BaseAPIModel):
    """Model for User address."""
    
    street: str = Field(..., description="Street address")
    suite: str = Field(..., description="Suite/apartment number")
    city: str = Field(..., description="City")
    zipcode: str = Field(..., description="ZIP code")
    geo: "Geo" = Field(..., description="Geographic coordinates")


class Geo(BaseAPIModel):
    """Model for geographic coordinates."""
    
    lat: str = Field(..., description="Latitude")
    lng: str = Field(..., description="Longitude")


class Company(BaseAPIModel):
    """Model for User company."""
    
    name: str = Field(..., description="Company name")
    catchPhrase: str = Field(..., description="Company catch phrase")
    bs: str = Field(..., description="Company business")


class User(BaseAPIModel):
    """Model for User resource."""
    
    id: int = Field(..., description="User ID")
    name: str = Field(..., description="Full name")
    username: str = Field(..., description="Username")
    email: EmailStr = Field(..., description="Email address")
    address: Address = Field(..., description="Address information")
    phone: str = Field(..., description="Phone number")
    website: str = Field(..., description="Website URL")
    company: Company = Field(..., description="Company information")
    
    @validator('id')
    def validate_id(cls, v: int) -> int:
        """Validate user ID is positive."""
        if v <= 0:
            raise ValueError("User ID must be positive")
        return v
    
    @validator('name')
    def validate_name(cls, v: str) -> str:
        """Validate name is not empty."""
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip()
    
    @validator('username')
    def validate_username(cls, v: str) -> str:
        """Validate username is not empty."""
        if not v.strip():
            raise ValueError("Username cannot be empty")
        return v.strip()


class CreateUserRequest(BaseAPIModel):
    """Model for creating a new user."""
    
    name: str = Field(..., description="Full name")
    username: str = Field(..., description="Username")
    email: EmailStr = Field(..., description="Email address")
    phone: Optional[str] = Field(None, description="Phone number")
    website: Optional[str] = Field(None, description="Website URL")
    
    @validator('name')
    def validate_name(cls, v: str) -> str:
        """Validate name is not empty."""
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip()
    
    @validator('username')
    def validate_username(cls, v: str) -> str:
        """Validate username is not empty."""
        if not v.strip():
            raise ValueError("Username cannot be empty")
        return v.strip()


class UpdateUserRequest(BaseAPIModel):
    """Model for updating a user."""
    
    name: Optional[str] = Field(None, description="Full name")
    username: Optional[str] = Field(None, description="Username")
    email: Optional[EmailStr] = Field(None, description="Email address")
    phone: Optional[str] = Field(None, description="Phone number")
    website: Optional[str] = Field(None, description="Website URL")
    
    @validator('name')
    def validate_name(cls, v: Optional[str]) -> Optional[str]:
        """Validate name is not empty if provided."""
        if v is not None and not v.strip():
            raise ValueError("Name cannot be empty")
        return v.strip() if v else v
    
    @validator('username')
    def validate_username(cls, v: Optional[str]) -> Optional[str]:
        """Validate username is not empty if provided."""
        if v is not None and not v.strip():
            raise ValueError("Username cannot be empty")
        return v.strip() if v else v


# Update forward references
Address.update_forward_refs()
