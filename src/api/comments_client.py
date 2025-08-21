"""Comments API client for JSONPlaceholder."""

from ..core.base_client import BaseAPIClient, APIResponseWrapper


class CommentsClient(BaseAPIClient):
    """Client for Comments API endpoints."""
    
    def get_all_comments(self) -> APIResponseWrapper:
        """Get all comments."""
        return self.get("/comments")
    
    def get_comment_by_id(self, comment_id: int) -> APIResponseWrapper:
        """Get a specific comment by ID."""
        return self.get(f"/comments/{comment_id}")
    
    def get_comments_by_post_id(self, post_id: int) -> APIResponseWrapper:
        """Get comments for a specific post using query parameter."""
        return self.get(f"/comments?postId={post_id}")
    
    def create_comment(self, comment_data: dict) -> APIResponseWrapper:
        """Create a new comment."""
        return self.post("/comments", data=comment_data)
    
    def update_comment(self, comment_id: int, comment_data: dict) -> APIResponseWrapper:
        """Update a comment (PUT - replace entire resource)."""
        return self.put(f"/comments/{comment_id}", data=comment_data)
    
    def patch_comment(self, comment_id: int, comment_data: dict) -> APIResponseWrapper:
        """Partially update a comment (PATCH)."""
        return self.patch(f"/comments/{comment_id}", data=comment_data)
    
    def delete_comment(self, comment_id: int) -> APIResponseWrapper:
        """Delete a comment."""
        return self.delete(f"/comments/{comment_id}")