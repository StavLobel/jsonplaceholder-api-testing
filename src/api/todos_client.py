"""Todos API client for JSONPlaceholder."""

from ..core.base_client import BaseAPIClient, APIResponseWrapper


class TodosClient(BaseAPIClient):
    """Client for Todos API endpoints."""
    
    def get_all_todos(self) -> APIResponseWrapper:
        """Get all todos."""
        return self.get("/todos")
    
    def get_todo_by_id(self, todo_id: int) -> APIResponseWrapper:
        """Get a specific todo by ID."""
        return self.get(f"/todos/{todo_id}")
    
    def get_todos_by_user_id(self, user_id: int) -> APIResponseWrapper:
        """Get all todos by a specific user."""
        return self.get(f"/todos?userId={user_id}")
    
    def get_completed_todos(self, completed: bool = True) -> APIResponseWrapper:
        """Get todos by completion status."""
        return self.get(f"/todos?completed={str(completed).lower()}")
    
    def create_todo(self, todo_data: dict) -> APIResponseWrapper:
        """Create a new todo."""
        return self.post("/todos", data=todo_data)
    
    def update_todo(self, todo_id: int, todo_data: dict) -> APIResponseWrapper:
        """Update a todo (PUT - replace entire resource)."""
        return self.put(f"/todos/{todo_id}", data=todo_data)
    
    def patch_todo(self, todo_id: int, todo_data: dict) -> APIResponseWrapper:
        """Partially update a todo (PATCH)."""
        return self.patch(f"/todos/{todo_id}", data=todo_data)
    
    def delete_todo(self, todo_id: int) -> APIResponseWrapper:
        """Delete a todo."""
        return self.delete(f"/todos/{todo_id}")