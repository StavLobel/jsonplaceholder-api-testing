"""Users API client for JSONPlaceholder."""

from ..core.base_client import BaseAPIClient, APIResponseWrapper


class UsersClient(BaseAPIClient):
    """Client for Users API endpoints."""
    
    def get_all_users(self) -> APIResponseWrapper:
        """Get all users."""
        return self.get("/users")
    
    def get_user_by_id(self, user_id: int) -> APIResponseWrapper:
        """Get a specific user by ID."""
        return self.get(f"/users/{user_id}")
    
    def get_user_posts(self, user_id: int) -> APIResponseWrapper:
        """Get posts for a specific user."""
        return self.get(f"/users/{user_id}/posts")
    
    def get_user_albums(self, user_id: int) -> APIResponseWrapper:
        """Get albums for a specific user."""
        return self.get(f"/users/{user_id}/albums")
    
    def get_user_todos(self, user_id: int) -> APIResponseWrapper:
        """Get todos for a specific user."""
        return self.get(f"/users/{user_id}/todos")
    
    def create_user(self, user_data: dict) -> APIResponseWrapper:
        """Create a new user."""
        return self.post("/users", data=user_data)
    
    def update_user(self, user_id: int, user_data: dict) -> APIResponseWrapper:
        """Update a user (PUT - replace entire resource)."""
        return self.put(f"/users/{user_id}", data=user_data)
    
    def patch_user(self, user_id: int, user_data: dict) -> APIResponseWrapper:
        """Partially update a user (PATCH)."""
        return self.patch(f"/users/{user_id}", data=user_data)
    
    def delete_user(self, user_id: int) -> APIResponseWrapper:
        """Delete a user."""
        return self.delete(f"/users/{user_id}")
