"""Tests for Users API endpoints."""

import pytest


@pytest.mark.users
@pytest.mark.get
@pytest.mark.smoke
def test_get_all_users(users_client):
    """Test getting all users."""
    response = users_client.get_all_users()
    
    assert response.ok
    assert response.status_code == 200
    
    users = response.json()
    assert isinstance(users, list)
    assert len(users) > 0
    
    # Check first user structure
    first_user = users[0]
    assert "id" in first_user
    assert "name" in first_user
    assert "username" in first_user
    assert "email" in first_user


@pytest.mark.users
@pytest.mark.get
@pytest.mark.smoke
def test_get_user_by_id(users_client):
    """Test getting a user by ID."""
    user_id = 1
    response = users_client.get_user_by_id(user_id)
    
    assert response.ok
    assert response.status_code == 200
    
    user = response.json()
    assert user["id"] == user_id
    assert "name" in user
    assert "username" in user
    assert "email" in user


@pytest.mark.users
@pytest.mark.get
@pytest.mark.regression
def test_get_user_posts(users_client):
    """Test getting posts for a specific user."""
    user_id = 1
    response = users_client.get_user_posts(user_id)
    
    assert response.ok
    assert response.status_code == 200
    
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) > 0
    
    # Check all posts belong to the user
    for post in posts:
        assert post["userId"] == user_id


@pytest.mark.users
@pytest.mark.get
@pytest.mark.regression
def test_get_user_albums(users_client):
    """Test getting albums for a specific user."""
    user_id = 1
    response = users_client.get_user_albums(user_id)
    
    assert response.ok
    assert response.status_code == 200
    
    albums = response.json()
    assert isinstance(albums, list)
    assert len(albums) > 0
    
    # Check all albums belong to the user
    for album in albums:
        assert album["userId"] == user_id


@pytest.mark.users
@pytest.mark.get
@pytest.mark.regression
def test_get_user_todos(users_client):
    """Test getting todos for a specific user."""
    user_id = 1
    response = users_client.get_user_todos(user_id)
    
    assert response.ok
    assert response.status_code == 200
    
    todos = response.json()
    assert isinstance(todos, list)
    assert len(todos) > 0
    
    # Check all todos belong to the user
    for todo in todos:
        assert todo["userId"] == user_id


@pytest.mark.users
@pytest.mark.post
@pytest.mark.regression
def test_create_user(users_client, sample_user_data):
    """Test creating a new user."""
    response = users_client.create_user(sample_user_data)
    
    assert response.ok
    assert response.status_code == 201
    
    created_user = response.json()
    assert created_user["name"] == sample_user_data["name"]
    assert created_user["username"] == sample_user_data["username"]
    assert created_user["email"] == sample_user_data["email"]
    assert "id" in created_user


@pytest.mark.users
@pytest.mark.put
@pytest.mark.regression
def test_update_user(users_client, sample_user_data):
    """Test updating a user with PUT."""
    user_id = 1
    response = users_client.update_user(user_id, sample_user_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_user = response.json()
    assert updated_user["id"] == user_id
    assert updated_user["name"] == sample_user_data["name"]
    assert updated_user["username"] == sample_user_data["username"]
    assert updated_user["email"] == sample_user_data["email"]


@pytest.mark.users
@pytest.mark.patch
@pytest.mark.regression
def test_patch_user(users_client):
    """Test partially updating a user with PATCH."""
    user_id = 1
    patch_data = {"name": "Updated User Name"}
    
    response = users_client.patch_user(user_id, patch_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_user = response.json()
    assert updated_user["id"] == user_id
    assert updated_user["name"] == patch_data["name"]


@pytest.mark.users
@pytest.mark.delete
@pytest.mark.regression
def test_delete_user(users_client):
    """Test deleting a user."""
    user_id = 1
    response = users_client.delete_user(user_id)
    
    assert response.ok
    assert response.status_code == 200


@pytest.mark.users
@pytest.mark.get
@pytest.mark.regression
def test_get_nonexistent_user(users_client):
    """Test getting a non-existent user returns 404."""
    user_id = 999999
    response = users_client.get_user_by_id(user_id)
    
    assert not response.ok
    assert response.status_code == 404
