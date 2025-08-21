"""Photos API client for JSONPlaceholder."""

from ..core.base_client import BaseAPIClient, APIResponseWrapper


class PhotosClient(BaseAPIClient):
    """Client for Photos API endpoints."""
    
    def get_all_photos(self) -> APIResponseWrapper:
        """Get all photos."""
        return self.get("/photos")
    
    def get_photo_by_id(self, photo_id: int) -> APIResponseWrapper:
        """Get a specific photo by ID."""
        return self.get(f"/photos/{photo_id}")
    
    def get_photos_by_album_id(self, album_id: int) -> APIResponseWrapper:
        """Get all photos by a specific album."""
        return self.get(f"/photos?albumId={album_id}")
    
    def create_photo(self, photo_data: dict) -> APIResponseWrapper:
        """Create a new photo."""
        return self.post("/photos", data=photo_data)
    
    def update_photo(self, photo_id: int, photo_data: dict) -> APIResponseWrapper:
        """Update a photo (PUT - replace entire resource)."""
        return self.put(f"/photos/{photo_id}", data=photo_data)
    
    def patch_photo(self, photo_id: int, photo_data: dict) -> APIResponseWrapper:
        """Partially update a photo (PATCH)."""
        return self.patch(f"/photos/{photo_id}", data=photo_data)
    
    def delete_photo(self, photo_id: int) -> APIResponseWrapper:
        """Delete a photo."""
        return self.delete(f"/photos/{photo_id}")