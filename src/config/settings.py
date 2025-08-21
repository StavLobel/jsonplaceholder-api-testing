"""Configuration management for JSONPlaceholder API testing framework."""

import os
from typing import Optional
from pydantic import BaseSettings, validator


class APISettings(BaseSettings):
    """Configuration settings for JSONPlaceholder API."""
    
    base_url: str = "https://jsonplaceholder.typicode.com"
    timeout: int = 30000  # milliseconds
    log_level: str = "INFO"
    
    @validator('base_url')
    def validate_base_url(cls, v: str) -> str:
        """Ensure base URL doesn't end with slash."""
        return v.rstrip('/')
    
    @validator('timeout')
    def validate_timeout(cls, v: int) -> int:
        """Ensure timeout is positive."""
        if v <= 0:
            raise ValueError("Timeout must be positive")
        return v
    
    @validator('log_level')
    def validate_log_level(cls, v: str) -> str:
        """Ensure log level is valid."""
        valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in valid_levels:
            raise ValueError(f"Log level must be one of {valid_levels}")
        return v.upper()
    
    class Config:
        """Pydantic configuration."""
        env_prefix = "JSONPLACEHOLDER_"
        case_sensitive = False


class TestSettings(BaseSettings):
    """Configuration settings for test execution."""
    
    timeout: int = 30  # seconds
    parallel_workers: int = 4
    
    @validator('timeout')
    def validate_timeout(cls, v: int) -> int:
        """Ensure timeout is positive."""
        if v <= 0:
            raise ValueError("Test timeout must be positive")
        return v
    
    @validator('parallel_workers')
    def validate_parallel_workers(cls, v: int) -> int:
        """Ensure parallel workers is positive."""
        if v <= 0:
            raise ValueError("Parallel workers must be positive")
        return v
    
    class Config:
        """Pydantic configuration."""
        env_prefix = "TEST_"
        case_sensitive = False


class GlobalSettings(BaseSettings):
    """Global application settings."""
    
    log_level: str = "INFO"
    environment: str = "local"
    
    class Config:
        """Pydantic configuration."""
        case_sensitive = False


def get_api_settings() -> APISettings:
    """Get API configuration settings."""
    return APISettings()


def get_test_settings() -> TestSettings:
    """Get test configuration settings."""
    return TestSettings()


def get_global_settings() -> GlobalSettings:
    """Get global configuration settings."""
    return GlobalSettings()


# Create global instances
api_settings = get_api_settings()
test_settings = get_test_settings()
global_settings = get_global_settings()
