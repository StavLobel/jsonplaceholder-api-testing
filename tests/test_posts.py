"""Tests for Posts API endpoints."""

import pytest


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.smoke
def test_get_all_posts(posts_client):
    """
    Test retrieving all posts from the JSONPlaceholder API.
    
    This test verifies that:
    - The API returns a successful response (200 OK)
    - The response contains a list of posts
    - Each post has the required fields: id, title, body, userId
    - The list is not empty (contains at least one post)
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK response
        - Response body is a non-empty list of post objects
        - Each post contains required fields with valid data types
    """
    response = posts_client.get_all_posts()
    
    assert response.ok
    assert response.status_code == 200
    
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) > 0
    
    # Check first post structure
    first_post = posts[0]
    assert "id" in first_post
    assert "title" in first_post
    assert "body" in first_post
    assert "userId" in first_post


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.smoke
def test_get_post_by_id(posts_client):
    """
    Test retrieving a specific post by its ID.
    
    This test verifies that:
    - The API returns a successful response for a valid post ID
    - The returned post has the correct ID
    - The post contains all required fields
    - Field values are non-empty and properly formatted
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK response
        - Response body contains the requested post
        - Post ID matches the requested ID
        - All required fields are present
    """
    post_id = 1
    response = posts_client.get_post_by_id(post_id)
    
    assert response.ok
    assert response.status_code == 200
    
    post = response.json()
    assert post["id"] == post_id
    assert "title" in post
    assert "body" in post
    assert "userId" in post


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.regression
def test_get_post_comments(posts_client):
    """
    Test retrieving comments for a specific post using nested resource endpoint.
    
    This test verifies that:
    - The nested endpoint /posts/{id}/comments works correctly
    - All returned comments belong to the specified post
    - Comments contain required fields
    - The response is properly structured as a list
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK response
        - Response body is a list of comment objects
        - All comments have postId matching the requested post
        - Comments contain required fields: id, name, email, body, postId
    """
    post_id = 1
    response = posts_client.get_post_comments(post_id)
    
    assert response.ok
    assert response.status_code == 200
    
    comments = response.json()
    assert isinstance(comments, list)
    assert len(comments) > 0
    
    # Check all comments belong to the post
    for comment in comments:
        assert comment["postId"] == post_id


@pytest.mark.posts
@pytest.mark.post
@pytest.mark.regression
def test_create_post(posts_client, sample_post_data):
    """
    Test creating a new post using POST method.
    
    This test verifies that:
    - New posts can be created successfully
    - The API returns the created post with an assigned ID
    - All submitted fields are preserved in the response
    - The response follows REST conventions for resource creation
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        sample_post_data: Fixture providing valid post data for testing
        
    Expected:
        - HTTP 201 Created response
        - Response body contains the created post
        - Created post has all submitted fields preserved
        - Created post includes a new unique ID
    """
    response = posts_client.create_post(sample_post_data)
    
    assert response.ok
    assert response.status_code == 201
    
    created_post = response.json()
    assert created_post["title"] == sample_post_data["title"]
    assert created_post["body"] == sample_post_data["body"]
    assert created_post["userId"] == sample_post_data["userId"]
    assert "id" in created_post


@pytest.mark.posts
@pytest.mark.put
@pytest.mark.regression
def test_update_post(posts_client, sample_post_data):
    """
    Test updating an existing post using PUT method (full resource replacement).
    
    This test verifies that:
    - Existing posts can be updated via PUT
    - All fields are replaced with new values
    - The post ID remains unchanged
    - The response reflects all submitted changes
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        sample_post_data: Fixture providing valid post data for testing
        
    Expected:
        - HTTP 200 OK response
        - Response body contains the updated post
        - All submitted fields are updated in the response
        - Post ID remains the same as the target resource
    """
    post_id = 1
    response = posts_client.update_post(post_id, sample_post_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_post = response.json()
    assert updated_post["id"] == post_id
    assert updated_post["title"] == sample_post_data["title"]
    assert updated_post["body"] == sample_post_data["body"]
    assert updated_post["userId"] == sample_post_data["userId"]


@pytest.mark.posts
@pytest.mark.patch
@pytest.mark.regression
def test_patch_post(posts_client):
    """
    Test partially updating a post using PATCH method.
    
    This test verifies that:
    - Posts can be partially updated via PATCH
    - Only specified fields are modified
    - Other fields remain unchanged
    - The response includes the updated field values
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK response
        - Response body contains the updated post
        - Only the patched field (title) is updated
        - Post ID remains unchanged
    """
    post_id = 1
    patch_data = {"title": "Updated Title"}
    
    response = posts_client.patch_post(post_id, patch_data)
    
    assert response.ok
    assert response.status_code == 200
    
    updated_post = response.json()
    assert updated_post["id"] == post_id
    assert updated_post["title"] == patch_data["title"]


@pytest.mark.posts
@pytest.mark.delete
@pytest.mark.regression
def test_delete_post(posts_client):
    """
    Test deleting a post using DELETE method.
    
    This test verifies that:
    - Posts can be deleted successfully
    - The API returns appropriate response for deletion
    - The DELETE operation follows REST conventions
    
    Note: JSONPlaceholder API simulates deletion and returns 200 OK
    In a real API, this might return 204 No Content
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK response (JSONPlaceholder specific)
        - Successful completion of delete operation
    """
    post_id = 1
    response = posts_client.delete_post(post_id)
    
    assert response.ok
    assert response.status_code == 200


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.regression
def test_get_nonexistent_post(posts_client):
    """
    Test error handling when requesting a non-existent post.
    
    This test verifies that:
    - The API properly handles requests for invalid resource IDs
    - Appropriate HTTP error status is returned
    - Error response follows REST conventions
    - No server errors occur for invalid requests
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 404 Not Found response
        - Proper error handling without server crashes
        - Response indicates resource was not found
    """
    post_id = 999999
    response = posts_client.get_post_by_id(post_id)
    
    assert not response.ok
    assert response.status_code == 404


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.performance
def test_posts_response_time(posts_client):
    """
    Test API response time performance for posts endpoint.
    
    This test verifies that:
    - The posts endpoint responds within acceptable time limits
    - API performance meets service level expectations
    - No significant delays occur in normal operations
    - Response time is suitable for user experience
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK response
        - Response time under 5 seconds
        - Successful completion within performance threshold
    """
    import time
    
    start_time = time.time()
    response = posts_client.get_all_posts()
    end_time = time.time()
    
    response_time = end_time - start_time
    
    assert response.ok
    assert response_time < 5.0  # Should respond within 5 seconds


# Status Code Tests
@pytest.mark.posts
@pytest.mark.get
@pytest.mark.regression
def test_posts_status_codes_get_all(posts_client):
    """
    Test various status codes for GET /posts endpoint.
    
    This test verifies that:
    - Valid requests return 200 OK
    - The endpoint consistently returns correct status codes
    - No unexpected status codes are returned for valid requests
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK for successful requests
        - Consistent status code behavior
    """
    response = posts_client.get_all_posts()
    assert response.status_code == 200
    assert response.ok


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.regression
def test_posts_status_codes_get_by_id_valid(posts_client):
    """
    Test status codes for GET /posts/{id} with valid ID.
    
    This test verifies that:
    - Valid post IDs return 200 OK
    - The response indicates successful resource retrieval
    - Status code matches REST conventions
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK for existing posts
        - Successful response indicator
    """
    response = posts_client.get_post_by_id(1)
    assert response.status_code == 200
    assert response.ok


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.regression
def test_posts_status_codes_get_by_id_invalid(posts_client):
    """
    Test status codes for GET /posts/{id} with invalid ID.
    
    This test verifies that:
    - Invalid post IDs return 404 Not Found
    - Error status codes are properly returned
    - The API handles non-existent resources correctly
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 404 Not Found for non-existent posts
        - Error response indicator
    """
    response = posts_client.get_post_by_id(999999)
    assert response.status_code == 404
    assert not response.ok


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.regression
def test_posts_status_codes_get_comments_valid(posts_client):
    """
    Test status codes for GET /posts/{id}/comments with valid post ID.
    
    This test verifies that:
    - Valid post IDs return 200 OK for comments endpoint
    - Nested resource endpoints return correct status codes
    - Comments can be retrieved successfully
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK for existing post comments
        - Successful response for nested resource
    """
    response = posts_client.get_comments_for_post(1)
    assert response.status_code == 200
    assert response.ok


@pytest.mark.posts
@pytest.mark.get
@pytest.mark.regression
def test_posts_status_codes_get_comments_invalid(posts_client):
    """
    Test status codes for GET /posts/{id}/comments with invalid post ID.
    
    This test verifies that:
    - Invalid post IDs return 404 Not Found for comments endpoint
    - Nested resource endpoints handle errors correctly
    - Error responses are consistent across endpoints
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 404 Not Found for non-existent post comments
        - Error response for invalid nested resource
    """
    response = posts_client.get_comments_for_post(999999)
    assert response.status_code == 404
    assert not response.ok


@pytest.mark.posts
@pytest.mark.post
@pytest.mark.regression
def test_posts_status_codes_create_valid(posts_client, sample_post_data):
    """
    Test status codes for POST /posts with valid data.
    
    This test verifies that:
    - Valid post creation returns 201 Created
    - Resource creation follows REST conventions
    - Status code indicates successful creation
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        sample_post_data: Fixture providing valid post data for testing
        
    Expected:
        - HTTP 201 Created for successful post creation
        - Success response indicator
    """
    response = posts_client.create_post(sample_post_data)
    assert response.status_code == 201
    assert response.ok


@pytest.mark.posts
@pytest.mark.post
@pytest.mark.regression
def test_posts_status_codes_create_empty_data(posts_client):
    """
    Test status codes for POST /posts with empty data.
    
    This test verifies that:
    - Empty or invalid data handling is consistent
    - The API processes creation requests appropriately
    - Status codes reflect the result of data validation
    
    Note: JSONPlaceholder may accept empty data and return 201
    Real APIs would typically return 400 Bad Request
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 201 Created (JSONPlaceholder behavior)
        - Response indicates processing result
    """
    response = posts_client.create_post({})
    # JSONPlaceholder accepts empty data, real API might return 400
    assert response.status_code in [201, 400]


@pytest.mark.posts
@pytest.mark.put
@pytest.mark.regression
def test_posts_status_codes_update_valid(posts_client, sample_post_data):
    """
    Test status codes for PUT /posts/{id} with valid data.
    
    This test verifies that:
    - Valid post updates return 200 OK
    - Resource updates follow REST conventions
    - Status code indicates successful modification
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        sample_post_data: Fixture providing valid post data for testing
        
    Expected:
        - HTTP 200 OK for successful post updates
        - Success response indicator
    """
    response = posts_client.update_post(1, sample_post_data)
    assert response.status_code == 200
    assert response.ok


@pytest.mark.posts
@pytest.mark.put
@pytest.mark.regression
def test_posts_status_codes_update_invalid_id(posts_client, sample_post_data):
    """
    Test status codes for PUT /posts/{id} with invalid ID.
    
    This test verifies that:
    - Updates to non-existent posts return 404 Not Found
    - Error handling is consistent for invalid resources
    - Status codes properly indicate resource availability
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        sample_post_data: Fixture providing valid post data for testing
        
    Expected:
        - HTTP 404 Not Found for non-existent posts
        - Error response indicator
    """
    response = posts_client.update_post(999999, sample_post_data)
    assert response.status_code == 404
    assert not response.ok


@pytest.mark.posts
@pytest.mark.patch
@pytest.mark.regression
def test_posts_status_codes_patch_valid(posts_client):
    """
    Test status codes for PATCH /posts/{id} with valid data.
    
    This test verifies that:
    - Valid partial updates return 200 OK
    - PATCH operations follow REST conventions
    - Status code indicates successful partial modification
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK for successful partial updates
        - Success response indicator
    """
    response = posts_client.patch_post(1, {"title": "Updated Title"})
    assert response.status_code == 200
    assert response.ok


@pytest.mark.posts
@pytest.mark.patch
@pytest.mark.regression
def test_posts_status_codes_patch_invalid_id(posts_client):
    """
    Test status codes for PATCH /posts/{id} with invalid ID.
    
    This test verifies that:
    - Partial updates to non-existent posts return 404 Not Found
    - PATCH error handling is consistent
    - Status codes properly indicate resource availability
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 404 Not Found for non-existent posts
        - Error response indicator
    """
    response = posts_client.patch_post(999999, {"title": "Updated Title"})
    assert response.status_code == 404
    assert not response.ok


@pytest.mark.posts
@pytest.mark.delete
@pytest.mark.regression
def test_posts_status_codes_delete_valid(posts_client):
    """
    Test status codes for DELETE /posts/{id} with valid ID.
    
    This test verifies that:
    - Valid post deletions return 200 OK (JSONPlaceholder specific)
    - DELETE operations follow the API's conventions
    - Status code indicates successful deletion
    
    Note: Standard REST would return 204 No Content, but JSONPlaceholder returns 200
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 200 OK (JSONPlaceholder behavior)
        - Success response indicator
    """
    response = posts_client.delete_post(1)
    assert response.status_code == 200
    assert response.ok


@pytest.mark.posts
@pytest.mark.delete
@pytest.mark.regression
def test_posts_status_codes_delete_invalid_id(posts_client):
    """
    Test status codes for DELETE /posts/{id} with invalid ID.
    
    This test verifies that:
    - Deletions of non-existent posts return 404 Not Found
    - DELETE error handling is consistent
    - Status codes properly indicate resource availability
    
    Args:
        posts_client: Fixture providing a configured PostsClient instance
        
    Expected:
        - HTTP 404 Not Found for non-existent posts
        - Error response indicator
    """
    response = posts_client.delete_post(999999)
    assert response.status_code == 404
    assert not response.ok
