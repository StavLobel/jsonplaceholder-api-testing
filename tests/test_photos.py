"""Tests for Photos API endpoints."""

import pytest


@pytest.mark.photos
@pytest.mark.get
@pytest.mark.smoke
def test_get_all_photos(photos_client):
    """Test getting all photos."""
    response = photos_client.get_all_photos()
    
    assert response.ok
    assert response.status_code == 200
    
    photos = response.json()
    assert isinstance(photos, list)
    assert len(photos) > 0
    
    # Check first photo structure
    first_photo = photos[0]
    assert "id" in first_photo
    assert "title" in first_photo
    assert "url" in first_photo
    assert "thumbnailUrl" in first_photo
    assert "albumId" in first_photo


@pytest.mark.photos
@pytest.mark.get
@pytest.mark.smoke
def test_get_photo_by_id(photos_client):
    """Test getting a photo by ID."""
    photo_id = 1
    response = photos_client.get_photo_by_id(photo_id)
    
    assert response.ok
    assert response.status_code == 200
    
    photo = response.json()
    assert photo["id"] == photo_id
    assert "title" in photo
    assert "url" in photo
    assert "thumbnailUrl" in photo
    assert "albumId" in photo


@pytest.mark.photos
@pytest.mark.get
@pytest.mark.regression
def test_get_photos_by_album_id(photos_client):
    """Test getting photos by album ID using query parameter."""
    album_id = 1
    response = photos_client.get_photos_by_album_id(album_id)
    
    assert response.ok
    assert response.status_code == 200
    
    photos = response.json()
    assert isinstance(photos, list)
    assert len(photos) > 0
    
    # Check all photos belong to the album
    for photo in photos:
        assert photo["albumId"] == album_id


@pytest.mark.photos
@pytest.mark.post
@pytest.mark.regression
def test_create_photo(photos_client, sample_photo_data):
    """Test creating a new photo."""
    response = photos_client.create_photo(sample_photo_data)
    
    assert response.ok
    assert response.status_code == 201
    
    created_photo = response.json()
    assert created_photo["title"] == sample_photo_data["title"]
    assert created_photo["url"] == sample_photo_data["url"]
    assert created_photo["thumbnailUrl"] == sample_photo_data["thumbnailUrl"]
    assert created_photo["albumId"] == sample_photo_data["albumId"]
    assert "id" in created_photo


@pytest.mark.photos
@pytest.mark.put
@pytest.mark.regression
def test_update_photo(photos_client, sample_photo_data):
    """Test updating a photo with PUT."""
    photo_id = 1
    response = photos_client.update_photo(photo_id, sample_photo_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_photo = response.json()
    assert updated_photo["id"] == photo_id
    assert updated_photo["title"] == sample_photo_data["title"]
    assert updated_photo["url"] == sample_photo_data["url"]
    assert updated_photo["thumbnailUrl"] == sample_photo_data["thumbnailUrl"]
    assert updated_photo["albumId"] == sample_photo_data["albumId"]


@pytest.mark.photos
@pytest.mark.patch
@pytest.mark.regression
def test_patch_photo(photos_client):
    """Test partially updating a photo with PATCH."""
    photo_id = 1
    patch_data = {"title": "Updated Photo Title"}
    
    response = photos_client.patch_photo(photo_id, patch_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_photo = response.json()
    assert updated_photo["id"] == photo_id
    assert updated_photo["title"] == patch_data["title"]


@pytest.mark.photos
@pytest.mark.delete
@pytest.mark.regression
def test_delete_photo(photos_client):
    """Test deleting a photo."""
    photo_id = 1
    response = photos_client.delete_photo(photo_id)
    
    assert response.ok
    assert response.status_code == 200


@pytest.mark.photos
@pytest.mark.get
@pytest.mark.regression
def test_get_nonexistent_photo(photos_client):
    """Test getting a non-existent photo returns 404."""
    photo_id = 999999
    response = photos_client.get_photo_by_id(photo_id)
    
    assert not response.ok
    assert response.status_code == 404
