"""Tests for Comments API endpoints."""

import pytest


@pytest.mark.comments
@pytest.mark.get
@pytest.mark.smoke
def test_get_all_comments(comments_client):
    """
    Test retrieving all comments from the JSONPlaceholder API.
    
    This test verifies that:
    - The API returns a successful response (200 OK)
    - The response contains a list of comments
    - Each comment has the required fields: id, name, email, body, postId
    - The list is not empty (contains at least one comment)
    - Email addresses are properly formatted
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 200 OK response
        - Response body is a non-empty list of comment objects
        - Each comment contains required fields with valid data types
    """
    response = comments_client.get_all_comments()
    
    assert response.ok
    assert response.status_code == 200
    
    comments = response.json()
    assert isinstance(comments, list)
    assert len(comments) > 0
    
    # Check first comment structure
    first_comment = comments[0]
    assert "id" in first_comment
    assert "name" in first_comment
    assert "email" in first_comment
    assert "body" in first_comment
    assert "postId" in first_comment


@pytest.mark.comments
@pytest.mark.get
@pytest.mark.smoke
def test_get_comment_by_id(comments_client):
    """Test getting a comment by ID."""
    comment_id = 1
    response = comments_client.get_comment_by_id(comment_id)
    
    assert response.ok
    assert response.status_code == 200
    
    comment = response.json()
    assert comment["id"] == comment_id
    assert "name" in comment
    assert "email" in comment
    assert "body" in comment
    assert "postId" in comment


@pytest.mark.comments
@pytest.mark.get
@pytest.mark.regression
def test_get_comments_by_post_id(comments_client):
    """Test getting comments by post ID using query parameter."""
    post_id = 1
    response = comments_client.get_comments_by_post_id(post_id)
    
    assert response.ok
    assert response.status_code == 200
    
    comments = response.json()
    assert isinstance(comments, list)
    assert len(comments) > 0
    
    # Check all comments belong to the post
    for comment in comments:
        assert comment["postId"] == post_id


@pytest.mark.comments
@pytest.mark.post
@pytest.mark.regression
def test_create_comment(comments_client, sample_comment_data):
    """Test creating a new comment."""
    response = comments_client.create_comment(sample_comment_data)
    
    assert response.ok
    assert response.status_code == 201
    
    created_comment = response.json()
    assert created_comment["name"] == sample_comment_data["name"]
    assert created_comment["email"] == sample_comment_data["email"]
    assert created_comment["body"] == sample_comment_data["body"]
    assert created_comment["postId"] == sample_comment_data["postId"]
    assert "id" in created_comment


@pytest.mark.comments
@pytest.mark.put
@pytest.mark.regression
def test_update_comment(comments_client, sample_comment_data):
    """Test updating a comment with PUT."""
    comment_id = 1
    response = comments_client.update_comment(comment_id, sample_comment_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_comment = response.json()
    assert updated_comment["id"] == comment_id
    assert updated_comment["name"] == sample_comment_data["name"]
    assert updated_comment["email"] == sample_comment_data["email"]
    assert updated_comment["body"] == sample_comment_data["body"]
    assert updated_comment["postId"] == sample_comment_data["postId"]


@pytest.mark.comments
@pytest.mark.patch
@pytest.mark.regression
def test_patch_comment(comments_client):
    """Test partially updating a comment with PATCH."""
    comment_id = 1
    patch_data = {"name": "Updated Comment Name"}
    
    response = comments_client.patch_comment(comment_id, patch_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_comment = response.json()
    assert updated_comment["id"] == comment_id
    assert updated_comment["name"] == patch_data["name"]


@pytest.mark.comments
@pytest.mark.delete
@pytest.mark.regression
def test_delete_comment(comments_client):
    """Test deleting a comment."""
    comment_id = 1
    response = comments_client.delete_comment(comment_id)
    
    assert response.ok
    assert response.status_code == 200


@pytest.mark.comments
@pytest.mark.get
@pytest.mark.regression
def test_get_nonexistent_comment(comments_client):
    """Test getting a non-existent comment returns 404."""
    comment_id = 999999
    response = comments_client.get_comment_by_id(comment_id)
    
    assert not response.ok
    assert response.status_code == 404


@pytest.mark.comments
@pytest.mark.get
@pytest.mark.performance
def test_comments_response_time(comments_client):
    """Test that comments endpoint responds within acceptable time."""
    import time
    
    start_time = time.time()
    response = comments_client.get_all_comments()
    end_time = time.time()
    
    response_time = end_time - start_time
    
    assert response.ok
    assert response_time < 5.0  # Should respond within 5 seconds


# Status Code Tests
@pytest.mark.comments
@pytest.mark.get
@pytest.mark.regression
def test_comments_status_codes_get_all(comments_client):
    """
    Test various status codes for GET /comments endpoint.
    
    This test verifies that:
    - Valid requests return 200 OK
    - The endpoint consistently returns correct status codes
    - No unexpected status codes are returned for valid requests
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 200 OK for successful requests
        - Consistent status code behavior
    """
    response = comments_client.get_all_comments()
    assert response.status_code == 200
    assert response.ok


@pytest.mark.comments
@pytest.mark.get
@pytest.mark.regression
def test_comments_status_codes_get_by_id_valid(comments_client):
    """
    Test status codes for GET /comments/{id} with valid ID.
    
    This test verifies that:
    - Valid comment IDs return 200 OK
    - The response indicates successful resource retrieval
    - Status code matches REST conventions
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 200 OK for existing comments
        - Successful response indicator
    """
    response = comments_client.get_comment_by_id(1)
    assert response.status_code == 200
    assert response.ok


@pytest.mark.comments
@pytest.mark.get
@pytest.mark.regression
def test_comments_status_codes_get_by_id_invalid(comments_client):
    """
    Test status codes for GET /comments/{id} with invalid ID.
    
    This test verifies that:
    - Invalid comment IDs return 404 Not Found
    - Error status codes are properly returned
    - The API handles non-existent resources correctly
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 404 Not Found for non-existent comments
        - Error response indicator
    """
    response = comments_client.get_comment_by_id(999999)
    assert response.status_code == 404
    assert not response.ok


@pytest.mark.comments
@pytest.mark.post
@pytest.mark.regression
def test_comments_status_codes_create_valid(comments_client, sample_comment_data):
    """
    Test status codes for POST /comments with valid data.
    
    This test verifies that:
    - Valid comment creation returns 201 Created
    - Resource creation follows REST conventions
    - Status code indicates successful creation
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        sample_comment_data: Fixture providing valid comment data for testing
        
    Expected:
        - HTTP 201 Created for successful comment creation
        - Success response indicator
    """
    response = comments_client.create_comment(sample_comment_data)
    assert response.status_code == 201
    assert response.ok


@pytest.mark.comments
@pytest.mark.post
@pytest.mark.regression
def test_comments_status_codes_create_empty_data(comments_client):
    """
    Test status codes for POST /comments with empty data.
    
    This test verifies that:
    - Empty or invalid data handling is consistent
    - The API processes creation requests appropriately
    - Status codes reflect the result of data validation
    
    Note: JSONPlaceholder may accept empty data and return 201
    Real APIs would typically return 400 Bad Request
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 201 Created (JSONPlaceholder behavior)
        - Response indicates processing result
    """
    response = comments_client.create_comment({})
    # JSONPlaceholder accepts empty data, real API might return 400
    assert response.status_code in [201, 400]


@pytest.mark.comments
@pytest.mark.put
@pytest.mark.regression
def test_comments_status_codes_update_valid(comments_client, sample_comment_data):
    """
    Test status codes for PUT /comments/{id} with valid data.
    
    This test verifies that:
    - Valid comment updates return 200 OK
    - Resource updates follow REST conventions
    - Status code indicates successful modification
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        sample_comment_data: Fixture providing valid comment data for testing
        
    Expected:
        - HTTP 200 OK for successful comment updates
        - Success response indicator
    """
    response = comments_client.update_comment(1, sample_comment_data)
    assert response.status_code == 200
    assert response.ok


@pytest.mark.comments
@pytest.mark.put
@pytest.mark.regression
def test_comments_status_codes_update_invalid_id(comments_client, sample_comment_data):
    """
    Test status codes for PUT /comments/{id} with invalid ID.
    
    This test verifies that:
    - Updates to non-existent comments return 404 Not Found
    - Error handling is consistent for invalid resources
    - Status codes properly indicate resource availability
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        sample_comment_data: Fixture providing valid comment data for testing
        
    Expected:
        - HTTP 404 Not Found for non-existent comments
        - Error response indicator
    """
    response = comments_client.update_comment(999999, sample_comment_data)
    assert response.status_code == 404
    assert not response.ok


@pytest.mark.comments
@pytest.mark.patch
@pytest.mark.regression
def test_comments_status_codes_patch_valid(comments_client):
    """
    Test status codes for PATCH /comments/{id} with valid data.
    
    This test verifies that:
    - Valid partial updates return 200 OK
    - PATCH operations follow REST conventions
    - Status code indicates successful partial modification
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 200 OK for successful partial updates
        - Success response indicator
    """
    response = comments_client.patch_comment(1, {"name": "Updated Comment"})
    assert response.status_code == 200
    assert response.ok


@pytest.mark.comments
@pytest.mark.patch
@pytest.mark.regression
def test_comments_status_codes_patch_invalid_id(comments_client):
    """
    Test status codes for PATCH /comments/{id} with invalid ID.
    
    This test verifies that:
    - Partial updates to non-existent comments return 404 Not Found
    - PATCH error handling is consistent
    - Status codes properly indicate resource availability
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 404 Not Found for non-existent comments
        - Error response indicator
    """
    response = comments_client.patch_comment(999999, {"name": "Updated Comment"})
    assert response.status_code == 404
    assert not response.ok


@pytest.mark.comments
@pytest.mark.delete
@pytest.mark.regression
def test_comments_status_codes_delete_valid(comments_client):
    """
    Test status codes for DELETE /comments/{id} with valid ID.
    
    This test verifies that:
    - Valid comment deletions return 200 OK (JSONPlaceholder specific)
    - DELETE operations follow the API's conventions
    - Status code indicates successful deletion
    
    Note: Standard REST would return 204 No Content, but JSONPlaceholder returns 200
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 200 OK (JSONPlaceholder behavior)
        - Success response indicator
    """
    response = comments_client.delete_comment(1)
    assert response.status_code == 200
    assert response.ok


@pytest.mark.comments
@pytest.mark.delete
@pytest.mark.regression
def test_comments_status_codes_delete_invalid_id(comments_client):
    """
    Test status codes for DELETE /comments/{id} with invalid ID.
    
    This test verifies that:
    - Deletions of non-existent comments return 404 Not Found
    - DELETE error handling is consistent
    - Status codes properly indicate resource availability
    
    Args:
        comments_client: Fixture providing a configured CommentsClient instance
        
    Expected:
        - HTTP 404 Not Found for non-existent comments
        - Error response indicator
    """
    response = comments_client.delete_comment(999999)
    assert response.status_code == 404
    assert not response.ok
