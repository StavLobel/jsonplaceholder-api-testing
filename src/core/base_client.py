"""Base API client for JSONPlaceholder API testing framework."""

import logging
from typing import Any, Dict, Optional, Union
from playwright.sync_api import APIRequestContext, APIResponse, Playwright, sync_playwright
from pydantic import BaseModel

from ..config.settings import api_settings


logger = logging.getLogger(__name__)


class APIResponseWrapper:
    """Wrapper for Playwright APIResponse with additional functionality."""
    
    def __init__(self, response: APIResponse):
        self._response = response
        self._json_data: Optional[Union[Dict[str, Any], list]] = None
        
    @property
    def status_code(self) -> int:
        """Get HTTP status code."""
        return self._response.status
    
    @property
    def ok(self) -> bool:
        """Check if request was successful."""
        return self._response.ok
    
    @property
    def headers(self) -> Dict[str, str]:
        """Get response headers."""
        return self._response.headers
    
    @property
    def url(self) -> str:
        """Get response URL."""
        return self._response.url
    
    def json(self) -> Union[Dict[str, Any], list]:
        """Get JSON response data."""
        if self._json_data is None:
            try:
                self._json_data = self._response.json()
            except Exception as e:
                logger.error(f"Failed to parse JSON response: {e}")
                raise
        return self._json_data
    
    def text(self) -> str:
        """Get response text."""
        return self._response.text()
    
    def validate_model(self, model_class: BaseModel) -> BaseModel:
        """Validate response against Pydantic model."""
        try:
            json_data = self.json()
            if isinstance(json_data, list):
                # Handle list responses
                return [model_class(**item) for item in json_data]
            else:
                return model_class(**json_data)
        except Exception as e:
            logger.error(f"Model validation failed: {e}")
            raise


class BaseAPIClient:
    """Base class for API clients."""
    
    def __init__(self, base_url: Optional[str] = None, timeout: Optional[int] = None):
        self.base_url = base_url or api_settings.base_url
        self.timeout = timeout or api_settings.timeout
        self._playwright: Optional[Playwright] = None
        self._context: Optional[APIRequestContext] = None
        
    def __enter__(self):
        """Context manager entry."""
        self.setup()
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.teardown()
        
    def setup(self) -> None:
        """Setup API client."""
        if self._playwright is None:
            self._playwright = sync_playwright().start()
            self._context = self._playwright.request.new_context(
                base_url=self.base_url,
                timeout=self.timeout
            )
            logger.info(f"API client initialized with base URL: {self.base_url}")
    
    def teardown(self) -> None:
        """Teardown API client."""
        if self._context:
            self._context.dispose()
            self._context = None
        if self._playwright:
            self._playwright.stop()
            self._playwright = None
            logger.info("API client disposed")
    
    @property
    def context(self) -> APIRequestContext:
        """Get API request context."""
        if self._context is None:
            raise RuntimeError("API client not initialized. Call setup() first.")
        return self._context
    
    def get(self, endpoint: str, **kwargs) -> APIResponseWrapper:
        """Make GET request."""
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        logger.debug(f"GET {url}")
        
        response = self.context.get(endpoint, **kwargs)
        logger.debug(f"Response: {response.status} {response.status_text}")
        
        return APIResponseWrapper(response)
    
    def post(self, endpoint: str, **kwargs) -> APIResponseWrapper:
        """Make POST request."""
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        logger.debug(f"POST {url}")
        
        response = self.context.post(endpoint, **kwargs)
        logger.debug(f"Response: {response.status} {response.status_text}")
        
        return APIResponseWrapper(response)
    
    def put(self, endpoint: str, **kwargs) -> APIResponseWrapper:
        """Make PUT request."""
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        logger.debug(f"PUT {url}")
        
        response = self.context.put(endpoint, **kwargs)
        logger.debug(f"Response: {response.status} {response.status_text}")
        
        return APIResponseWrapper(response)
    
    def patch(self, endpoint: str, **kwargs) -> APIResponseWrapper:
        """Make PATCH request."""
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        logger.debug(f"PATCH {url}")
        
        response = self.context.patch(endpoint, **kwargs)
        logger.debug(f"Response: {response.status} {response.status_text}")
        
        return APIResponseWrapper(response)
    
    def delete(self, endpoint: str, **kwargs) -> APIResponseWrapper:
        """Make DELETE request."""
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        logger.debug(f"DELETE {url}")
        
        response = self.context.delete(endpoint, **kwargs)
        logger.debug(f"Response: {response.status} {response.status_text}")
        
        return APIResponseWrapper(response)
