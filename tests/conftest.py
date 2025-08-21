"""Pytest configuration and fixtures for JSONPlaceholder API testing."""

import pytest
from typing import Generator, Dict, Any
from src.api.posts_client import PostsClient
from src.api.comments_client import CommentsClient
from src.api.users_client import UsersClient
from src.api.albums_client import AlbumsClient
from src.api.photos_client import PhotosClient
from src.api.todos_client import TodosClient
from src.core.base_client import BaseAPIClient
from testdata.data_loader import test_data_loader


def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line("markers", "posts: marks tests as posts API tests")
    config.addinivalue_line("markers", "comments: marks tests as comments API tests")
    config.addinivalue_line("markers", "users: marks tests as users API tests")
    config.addinivalue_line("markers", "albums: marks tests as albums API tests")
    config.addinivalue_line("markers", "photos: marks tests as photos API tests")
    config.addinivalue_line("markers", "todos: marks tests as todos API tests")
    config.addinivalue_line("markers", "get: marks tests as GET request tests")
    config.addinivalue_line("markers", "post: marks tests as POST request tests")
    config.addinivalue_line("markers", "put: marks tests as PUT request tests")
    config.addinivalue_line("markers", "patch: marks tests as PATCH request tests")
    config.addinivalue_line("markers", "delete: marks tests as DELETE request tests")
    config.addinivalue_line("markers", "positive: marks tests as positive tests (valid scenarios)")
    config.addinivalue_line("markers", "negative: marks tests as negative tests (invalid scenarios, error handling)")


@pytest.fixture(scope="function")
def base_client() -> Generator[BaseAPIClient, None, None]:
    """Create a base API client instance."""
    client = BaseAPIClient()
    client.setup()
    yield client
    client.teardown()


@pytest.fixture(scope="class")
def posts_client() -> Generator[PostsClient, None, None]:
    """Create a Posts API client instance."""
    client = PostsClient()
    client.setup()
    yield client
    client.teardown()


@pytest.fixture(scope="class")
def comments_client() -> Generator[CommentsClient, None, None]:
    """Create a Comments API client instance."""
    client = CommentsClient()
    client.setup()
    yield client
    client.teardown()


@pytest.fixture(scope="class")
def users_client() -> Generator[UsersClient, None, None]:
    """Create a Users API client instance."""
    client = UsersClient()
    client.setup()
    yield client
    client.teardown()


@pytest.fixture(scope="class")
def albums_client() -> Generator[AlbumsClient, None, None]:
    """Create an Albums API client instance."""
    client = AlbumsClient()
    client.setup()
    yield client
    client.teardown()


@pytest.fixture(scope="class")
def photos_client() -> Generator[PhotosClient, None, None]:
    """Create a Photos API client instance."""
    client = PhotosClient()
    client.setup()
    yield client
    client.teardown()


@pytest.fixture(scope="class")
def todos_client() -> Generator[TodosClient, None, None]:
    """Create a Todos API client instance."""
    client = TodosClient()
    client.setup()
    yield client
    client.teardown()


# Test Data Fixtures
@pytest.fixture(scope="session")
def posts_test_data() -> Dict[str, Any]:
    """Load posts test data from JSON file."""
    return test_data_loader.get_posts_data()


@pytest.fixture(scope="session")
def comments_test_data() -> Dict[str, Any]:
    """Load comments test data from JSON file."""
    return test_data_loader.get_comments_data()


@pytest.fixture(scope="session")
def users_test_data() -> Dict[str, Any]:
    """Load users test data from JSON file."""
    return test_data_loader.get_users_data()


@pytest.fixture(scope="session")
def albums_test_data() -> Dict[str, Any]:
    """Load albums test data from JSON file."""
    return test_data_loader.get_albums_data()


@pytest.fixture(scope="session")
def photos_test_data() -> Dict[str, Any]:
    """Load photos test data from JSON file."""
    return test_data_loader.get_photos_data()


@pytest.fixture(scope="session")
def todos_test_data() -> Dict[str, Any]:
    """Load todos test data from JSON file."""
    return test_data_loader.get_todos_data()


@pytest.fixture(scope="session")
def test_ids() -> Dict[str, Any]:
    """Load test IDs data from JSON file."""
    return test_data_loader.get_test_ids()


# Sample Data Fixtures (for backward compatibility and convenience)
@pytest.fixture(scope="session")
def sample_post_data(posts_test_data) -> Dict[str, Any]:
    """Sample post data for testing."""
    return posts_test_data["valid_post"]


@pytest.fixture(scope="session")
def sample_comment_data(comments_test_data) -> Dict[str, Any]:
    """Sample comment data for testing."""
    return comments_test_data["valid_comment"]


@pytest.fixture(scope="session")
def sample_user_data(users_test_data) -> Dict[str, Any]:
    """Sample user data for testing."""
    return users_test_data["valid_user"]


@pytest.fixture(scope="session")
def sample_album_data(albums_test_data) -> Dict[str, Any]:
    """Sample album data for testing."""
    return albums_test_data["valid_album"]


@pytest.fixture(scope="session")
def sample_photo_data(photos_test_data) -> Dict[str, Any]:
    """Sample photo data for testing."""
    return photos_test_data["valid_photo"]


@pytest.fixture(scope="session")
def sample_todo_data(todos_test_data) -> Dict[str, Any]:
    """Sample todo data for testing."""
    return todos_test_data["valid_todo"]


# Positive Test Data Fixtures
@pytest.fixture(scope="session")
def positive_post_data(posts_test_data) -> Dict[str, Any]:
    """Positive test data for posts (valid scenarios)."""
    return {
        "valid": posts_test_data["valid_post"],
        "minimal": posts_test_data["minimal_post"],
        "long": posts_test_data["long_post"],
        "unicode": posts_test_data["unicode_post"],
        "update": posts_test_data["update_data"],
        "patch": posts_test_data["patch_data"]
    }


@pytest.fixture(scope="session")
def positive_comment_data(comments_test_data) -> Dict[str, Any]:
    """Positive test data for comments (valid scenarios)."""
    return {
        "valid": comments_test_data["valid_comment"],
        "minimal": comments_test_data["minimal_comment"],
        "long": comments_test_data["long_comment"],
        "special_email": comments_test_data["special_email_comment"],
        "unicode": comments_test_data["unicode_comment"],
        "update": comments_test_data["update_data"],
        "patch": comments_test_data["patch_data"]
    }


@pytest.fixture(scope="session")
def positive_user_data(users_test_data) -> Dict[str, Any]:
    """Positive test data for users (valid scenarios)."""
    return {
        "valid": users_test_data["valid_user"],
        "minimal": users_test_data["minimal_user"],
        "international": users_test_data["international_user"],
        "unicode": users_test_data["unicode_user"],
        "corporate": users_test_data["corporate_user"],
        "update": users_test_data["update_data"],
        "patch": users_test_data["patch_data"]
    }


@pytest.fixture(scope="session")
def positive_album_data(albums_test_data) -> Dict[str, Any]:
    """Positive test data for albums (valid scenarios)."""
    return {
        "valid": albums_test_data["valid_album"],
        "minimal": albums_test_data["minimal_album"],
        "long_title": albums_test_data["long_title_album"],
        "unicode": albums_test_data["unicode_album"],
        "personal": albums_test_data["personal_album"],
        "professional": albums_test_data["professional_album"],
        "update": albums_test_data["update_data"],
        "patch": albums_test_data["patch_data"]
    }


@pytest.fixture(scope="session")
def positive_photo_data(photos_test_data) -> Dict[str, Any]:
    """Positive test data for photos (valid scenarios)."""
    return {
        "valid": photos_test_data["valid_photo"],
        "minimal": photos_test_data["minimal_photo"],
        "high_res": photos_test_data["high_res_photo"],
        "unicode": photos_test_data["unicode_photo"],
        "landscape": photos_test_data["landscape_photo"],
        "portrait": photos_test_data["portrait_photo"],
        "update": photos_test_data["update_data"],
        "patch": photos_test_data["patch_data"]
    }


@pytest.fixture(scope="session")
def positive_todo_data(todos_test_data) -> Dict[str, Any]:
    """Positive test data for todos (valid scenarios)."""
    return {
        "valid": todos_test_data["valid_todo"],
        "completed": todos_test_data["completed_todo"],
        "minimal": todos_test_data["minimal_todo"],
        "unicode": todos_test_data["unicode_todo"],
        "urgent": todos_test_data["urgent_todo"],
        "routine": todos_test_data["routine_todo"],
        "update": todos_test_data["update_data"],
        "patch": todos_test_data["patch_data"]
    }


# Negative Test Data Fixtures
@pytest.fixture(scope="session")
def negative_post_data(posts_test_data) -> Dict[str, Any]:
    """Negative test data for posts (invalid scenarios)."""
    return {
        "invalid_user": posts_test_data["invalid_user_post"],
        "special_chars": posts_test_data["special_chars_post"],
        "empty": {}
    }


@pytest.fixture(scope="session")
def negative_comment_data(comments_test_data) -> Dict[str, Any]:
    """Negative test data for comments (invalid scenarios)."""
    return {
        "invalid_email": comments_test_data["invalid_email_comment"],
        "invalid_post": comments_test_data["invalid_post_comment"],
        "empty": {}
    }


@pytest.fixture(scope="session")
def negative_user_data(users_test_data) -> Dict[str, Any]:
    """Negative test data for users (invalid scenarios)."""
    return {
        "invalid_email": users_test_data["invalid_email_user"],
        "empty": {}
    }


@pytest.fixture(scope="session")
def negative_album_data(albums_test_data) -> Dict[str, Any]:
    """Negative test data for albums (invalid scenarios)."""
    return {
        "invalid_user": albums_test_data["invalid_user_album"],
        "special_chars": albums_test_data["special_chars_album"],
        "empty": {}
    }


@pytest.fixture(scope="session")
def negative_photo_data(photos_test_data) -> Dict[str, Any]:
    """Negative test data for photos (invalid scenarios)."""
    return {
        "invalid_album": photos_test_data["invalid_album_photo"],
        "special_chars": photos_test_data["special_chars_photo"],
        "empty": {}
    }


@pytest.fixture(scope="session")
def negative_todo_data(todos_test_data) -> Dict[str, Any]:
    """Negative test data for todos (invalid scenarios)."""
    return {
        "invalid_user": todos_test_data["invalid_user_todo"],
        "special_chars": todos_test_data["special_chars_todo"],
        "empty": {}
    }


# Valid IDs Fixtures
@pytest.fixture(scope="session")
def valid_post_ids(test_ids) -> list:
    """Valid post IDs for testing."""
    return test_ids["valid_ids"]["posts"]


@pytest.fixture(scope="session")
def valid_comment_ids(test_ids) -> list:
    """Valid comment IDs for testing."""
    return test_ids["valid_ids"]["comments"]


@pytest.fixture(scope="session")
def valid_user_ids(test_ids) -> list:
    """Valid user IDs for testing."""
    return test_ids["valid_ids"]["users"]


@pytest.fixture(scope="session")
def valid_album_ids(test_ids) -> list:
    """Valid album IDs for testing."""
    return test_ids["valid_ids"]["albums"]


@pytest.fixture(scope="session")
def valid_photo_ids(test_ids) -> list:
    """Valid photo IDs for testing."""
    return test_ids["valid_ids"]["photos"]


@pytest.fixture(scope="session")
def valid_todo_ids(test_ids) -> list:
    """Valid todo IDs for testing."""
    return test_ids["valid_ids"]["todos"]


# Invalid IDs Fixtures
@pytest.fixture(scope="session")
def invalid_ids(test_ids) -> Dict[str, list]:
    """Invalid IDs for negative testing."""
    return test_ids["invalid_ids"]