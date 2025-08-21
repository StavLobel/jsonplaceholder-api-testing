"""Albums API client for JSONPlaceholder."""

from ..core.base_client import BaseAPIClient, APIResponseWrapper


class AlbumsClient(BaseAPIClient):
    """Client for Albums API endpoints."""
    
    def get_all_albums(self) -> APIResponseWrapper:
        """Get all albums."""
        return self.get("/albums")
    
    def get_album_by_id(self, album_id: int) -> APIResponseWrapper:
        """Get a specific album by ID."""
        return self.get(f"/albums/{album_id}")
    
    def get_album_photos(self, album_id: int) -> APIResponseWrapper:
        """Get photos for a specific album."""
        return self.get(f"/albums/{album_id}/photos")
    
    def get_albums_by_user_id(self, user_id: int) -> APIResponseWrapper:
        """Get all albums by a specific user."""
        return self.get(f"/albums?userId={user_id}")
    
    def create_album(self, album_data: dict) -> APIResponseWrapper:
        """Create a new album."""
        return self.post("/albums", data=album_data)
    
    def update_album(self, album_id: int, album_data: dict) -> APIResponseWrapper:
        """Update an album (PUT - replace entire resource)."""
        return self.put(f"/albums/{album_id}", data=album_data)
    
    def patch_album(self, album_id: int, album_data: dict) -> APIResponseWrapper:
        """Partially update an album (PATCH)."""
        return self.patch(f"/albums/{album_id}", data=album_data)
    
    def delete_album(self, album_id: int) -> APIResponseWrapper:
        """Delete an album."""
        return self.delete(f"/albums/{album_id}")