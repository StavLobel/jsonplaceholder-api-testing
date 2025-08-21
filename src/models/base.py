"""Base models for JSONPlaceholder API responses."""

from pydantic import BaseModel, Field
from typing import Any, Dict, Optional


class BaseAPIModel(BaseModel):
    """Base model for all API responses."""
    
    class Config:
        """Pydantic configuration."""
        extra = "forbid"  # Forbid extra fields not defined in model
        validate_assignment = True  # Validate on assignment
        use_enum_values = True  # Use enum values instead of enum objects
        
    def dict_extra(self) -> Dict[str, Any]:
        """Get dictionary representation with extra fields."""
        return self.dict(exclude_unset=True)


class ErrorResponse(BaseAPIModel):
    """Model for API error responses."""
    
    error: str = Field(..., description="Error message")
    status: Optional[int] = Field(None, description="HTTP status code")
    message: Optional[str] = Field(None, description="Detailed error message")
