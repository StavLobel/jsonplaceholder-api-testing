"""Posts API client for JSONPlaceholder."""

from ..core.base_client import BaseAPIClient, APIResponseWrapper


class PostsClient(BaseAPIClient):
    """Client for Posts API endpoints."""
    
    def get_all_posts(self) -> APIResponseWrapper:
        """Get all posts."""
        return self.get("/posts")
    
    def get_post_by_id(self, post_id: int) -> APIResponseWrapper:
        """Get a specific post by ID."""
        return self.get(f"/posts/{post_id}")
    
    def get_post_comments(self, post_id: int) -> APIResponseWrapper:
        """Get comments for a specific post."""
        return self.get(f"/posts/{post_id}/comments")
    
    def create_post(self, post_data: dict) -> APIResponseWrapper:
        """Create a new post."""
        return self.post("/posts", data=post_data)
    
    def update_post(self, post_id: int, post_data: dict) -> APIResponseWrapper:
        """Update a post (PUT - replace entire resource)."""
        return self.put(f"/posts/{post_id}", data=post_data)
    
    def patch_post(self, post_id: int, post_data: dict) -> APIResponseWrapper:
        """Partially update a post (PATCH)."""
        return self.patch(f"/posts/{post_id}", data=post_data)
    
    def delete_post(self, post_id: int) -> APIResponseWrapper:
        """Delete a post."""
        return self.delete(f"/posts/{post_id}")