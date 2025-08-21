"""Tests for Todos API endpoints."""

import pytest


@pytest.mark.todos
@pytest.mark.get
@pytest.mark.smoke
def test_get_all_todos(todos_client):
    """Test getting all todos."""
    response = todos_client.get_all_todos()
    
    assert response.ok
    assert response.status_code == 200
    
    todos = response.json()
    assert isinstance(todos, list)
    assert len(todos) > 0
    
    # Check first todo structure
    first_todo = todos[0]
    assert "id" in first_todo
    assert "title" in first_todo
    assert "completed" in first_todo
    assert "userId" in first_todo


@pytest.mark.todos
@pytest.mark.get
@pytest.mark.smoke
def test_get_todo_by_id(todos_client):
    """Test getting a todo by ID."""
    todo_id = 1
    response = todos_client.get_todo_by_id(todo_id)
    
    assert response.ok
    assert response.status_code == 200
    
    todo = response.json()
    assert todo["id"] == todo_id
    assert "title" in todo
    assert "completed" in todo
    assert "userId" in todo


@pytest.mark.todos
@pytest.mark.get
@pytest.mark.regression
def test_get_todos_by_user_id(todos_client):
    """Test getting todos by user ID using query parameter."""
    user_id = 1
    response = todos_client.get_todos_by_user_id(user_id)
    
    assert response.ok
    assert response.status_code == 200
    
    todos = response.json()
    assert isinstance(todos, list)
    assert len(todos) > 0
    
    # Check all todos belong to the user
    for todo in todos:
        assert todo["userId"] == user_id


@pytest.mark.todos
@pytest.mark.get
@pytest.mark.regression
def test_get_completed_todos(todos_client):
    """Test getting completed todos."""
    response = todos_client.get_completed_todos(True)
    
    assert response.ok
    assert response.status_code == 200
    
    todos = response.json()
    assert isinstance(todos, list)
    
    # Check all todos are completed
    for todo in todos:
        assert todo["completed"] is True


@pytest.mark.todos
@pytest.mark.get
@pytest.mark.regression
def test_get_incomplete_todos(todos_client):
    """Test getting incomplete todos."""
    response = todos_client.get_completed_todos(False)
    
    assert response.ok
    assert response.status_code == 200
    
    todos = response.json()
    assert isinstance(todos, list)
    
    # Check all todos are incomplete
    for todo in todos:
        assert todo["completed"] is False


@pytest.mark.todos
@pytest.mark.post
@pytest.mark.regression
def test_create_todo(todos_client, sample_todo_data):
    """Test creating a new todo."""
    response = todos_client.create_todo(sample_todo_data)
    
    assert response.ok
    assert response.status_code == 201
    
    created_todo = response.json()
    assert created_todo["title"] == sample_todo_data["title"]
    assert created_todo["completed"] == sample_todo_data["completed"]
    assert created_todo["userId"] == sample_todo_data["userId"]
    assert "id" in created_todo


@pytest.mark.todos
@pytest.mark.put
@pytest.mark.regression
def test_update_todo(todos_client, sample_todo_data):
    """Test updating a todo with PUT."""
    todo_id = 1
    response = todos_client.update_todo(todo_id, sample_todo_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_todo = response.json()
    assert updated_todo["id"] == todo_id
    assert updated_todo["title"] == sample_todo_data["title"]
    assert updated_todo["completed"] == sample_todo_data["completed"]
    assert updated_todo["userId"] == sample_todo_data["userId"]


@pytest.mark.todos
@pytest.mark.patch
@pytest.mark.regression
def test_patch_todo(todos_client):
    """Test partially updating a todo with PATCH."""
    todo_id = 1
    patch_data = {"completed": True}
    
    response = todos_client.patch_todo(todo_id, patch_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_todo = response.json()
    assert updated_todo["id"] == todo_id
    assert updated_todo["completed"] == patch_data["completed"]


@pytest.mark.todos
@pytest.mark.delete
@pytest.mark.regression
def test_delete_todo(todos_client):
    """Test deleting a todo."""
    todo_id = 1
    response = todos_client.delete_todo(todo_id)
    
    assert response.ok
    assert response.status_code == 200


@pytest.mark.todos
@pytest.mark.get
@pytest.mark.regression
def test_get_nonexistent_todo(todos_client):
    """Test getting a non-existent todo returns 404."""
    todo_id = 999999
    response = todos_client.get_todo_by_id(todo_id)
    
    assert not response.ok
    assert response.status_code == 404
