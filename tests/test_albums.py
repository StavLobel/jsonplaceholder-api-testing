"""Tests for Albums API endpoints."""

import pytest


@pytest.mark.albums
@pytest.mark.get
@pytest.mark.smoke
def test_get_all_albums(albums_client):
    """Test getting all albums."""
    response = albums_client.get_all_albums()
    
    assert response.ok
    assert response.status_code == 200
    
    albums = response.json()
    assert isinstance(albums, list)
    assert len(albums) > 0
    
    # Check first album structure
    first_album = albums[0]
    assert "id" in first_album
    assert "title" in first_album
    assert "userId" in first_album


@pytest.mark.albums
@pytest.mark.get
@pytest.mark.smoke
def test_get_album_by_id(albums_client):
    """Test getting an album by ID."""
    album_id = 1
    response = albums_client.get_album_by_id(album_id)
    
    assert response.ok
    assert response.status_code == 200
    
    album = response.json()
    assert album["id"] == album_id
    assert "title" in album
    assert "userId" in album


@pytest.mark.albums
@pytest.mark.get
@pytest.mark.regression
def test_get_album_photos(albums_client):
    """Test getting photos for a specific album."""
    album_id = 1
    response = albums_client.get_album_photos(album_id)
    
    assert response.ok
    assert response.status_code == 200
    
    photos = response.json()
    assert isinstance(photos, list)
    assert len(photos) > 0
    
    # Check all photos belong to the album
    for photo in photos:
        assert photo["albumId"] == album_id


@pytest.mark.albums
@pytest.mark.get
@pytest.mark.regression
def test_get_albums_by_user_id(albums_client):
    """Test getting albums by user ID using query parameter."""
    user_id = 1
    response = albums_client.get_albums_by_user_id(user_id)
    
    assert response.ok
    assert response.status_code == 200
    
    albums = response.json()
    assert isinstance(albums, list)
    assert len(albums) > 0
    
    # Check all albums belong to the user
    for album in albums:
        assert album["userId"] == user_id


@pytest.mark.albums
@pytest.mark.post
@pytest.mark.regression
def test_create_album(albums_client, sample_album_data):
    """Test creating a new album."""
    response = albums_client.create_album(sample_album_data)
    
    assert response.ok
    assert response.status_code == 201
    
    created_album = response.json()
    assert created_album["title"] == sample_album_data["title"]
    assert created_album["userId"] == sample_album_data["userId"]
    assert "id" in created_album


@pytest.mark.albums
@pytest.mark.put
@pytest.mark.regression
def test_update_album(albums_client, sample_album_data):
    """Test updating an album with PUT."""
    album_id = 1
    response = albums_client.update_album(album_id, sample_album_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_album = response.json()
    assert updated_album["id"] == album_id
    assert updated_album["title"] == sample_album_data["title"]
    assert updated_album["userId"] == sample_album_data["userId"]


@pytest.mark.albums
@pytest.mark.patch
@pytest.mark.regression
def test_patch_album(albums_client):
    """Test partially updating an album with PATCH."""
    album_id = 1
    patch_data = {"title": "Updated Album Title"}
    
    response = albums_client.patch_album(album_id, patch_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_album = response.json()
    assert updated_album["id"] == album_id
    assert updated_album["title"] == patch_data["title"]


@pytest.mark.albums
@pytest.mark.delete
@pytest.mark.regression
def test_delete_album(albums_client):
    """Test deleting an album."""
    album_id = 1
    response = albums_client.delete_album(album_id)
    
    assert response.ok
    assert response.status_code == 200


@pytest.mark.albums
@pytest.mark.get
@pytest.mark.regression
def test_get_nonexistent_album(albums_client):
    """Test getting a non-existent album returns 404."""
    album_id = 999999
    response = albums_client.get_album_by_id(album_id)
    
    assert not response.ok
    assert response.status_code == 404
