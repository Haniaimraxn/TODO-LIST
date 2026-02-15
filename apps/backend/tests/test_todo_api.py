import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from apps.backend.src.main import app
from apps.backend.src.models.user import User
from apps.backend.src.models.todo import Todo
from apps.backend.src.utils.token_utils import create_access_token


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_get_user_todos_authenticated(client: TestClient):
    # Create a mock user and token
    user_id = "test-user-id"
    token_data = {"sub": user_id}
    token = create_access_token(token_data)
    
    # Test getting user's todos with valid token
    response = client.get(f"/users/{user_id}/todos", 
                         headers={"Authorization": f"Bearer {token}"})
    
    # Should return 200 OK or 404 if user doesn't exist in DB
    assert response.status_code in [200, 404]


def test_create_todo_authenticated(client: TestClient):
    # Create a mock user and token
    user_id = "test-user-id"
    token_data = {"sub": user_id}
    token = create_access_token(token_data)
    
    # Test creating a todo with valid token
    todo_data = {
        "title": "Test Todo",
        "description": "Test Description",
        "status": "pending",
        "priority": "medium"
    }
    
    response = client.post(f"/users/{user_id}/todos", 
                          json=todo_data,
                          headers={"Authorization": f"Bearer {token}"})
    
    # Should return 200 OK or 404 if user doesn't exist in DB
    assert response.status_code in [200, 404]


def test_get_specific_todo_authenticated(client: TestClient):
    # Create a mock user and token
    user_id = "test-user-id"
    todo_id = "test-todo-id"
    token_data = {"sub": user_id}
    token = create_access_token(token_data)
    
    # Test getting a specific todo with valid token
    response = client.get(f"/users/{user_id}/todos/{todo_id}",
                         headers={"Authorization": f"Bearer {token}"})
    
    # Should return 404 (todo not found) or 403 (forbidden) if ownership check works
    assert response.status_code in [404, 403]


def test_update_todo_authenticated(client: TestClient):
    # Create a mock user and token
    user_id = "test-user-id"
    todo_id = "test-todo-id"
    token_data = {"sub": user_id}
    token = create_access_token(token_data)
    
    # Test updating a todo with valid token
    update_data = {
        "title": "Updated Todo",
        "status": "in_progress"
    }
    
    response = client.put(f"/users/{user_id}/todos/{todo_id}",
                         json=update_data,
                         headers={"Authorization": f"Bearer {token}"})
    
    # Should return 404 (todo not found) or 403 (forbidden) if ownership check works
    assert response.status_code in [404, 403]


def test_delete_todo_authenticated(client: TestClient):
    # Create a mock user and token
    user_id = "test-user-id"
    todo_id = "test-todo-id"
    token_data = {"sub": user_id}
    token = create_access_token(token_data)
    
    # Test deleting a todo with valid token
    response = client.delete(f"/users/{user_id}/todos/{todo_id}",
                            headers={"Authorization": f"Bearer {token}"})
    
    # Should return 404 (todo not found) or 403 (forbidden) if ownership check works
    assert response.status_code in [404, 403]


def test_unauthorized_access_to_protected_endpoints(client: TestClient):
    # Test accessing protected endpoints without token
    user_id = "test-user-id"
    todo_id = "test-todo-id"
    
    # Try to access protected endpoints without authorization
    response = client.get(f"/users/{user_id}/todos")
    assert response.status_code == 403  # Forbidden due to missing token
    
    response = client.post(f"/users/{user_id}/todos", json={"title": "Test"})
    assert response.status_code == 403  # Forbidden due to missing token
    
    response = client.get(f"/users/{user_id}/todos/{todo_id}")
    assert response.status_code == 403  # Forbidden due to missing token
    
    response = client.put(f"/users/{user_id}/todos/{todo_id}", json={"title": "Updated"})
    assert response.status_code == 403  # Forbidden due to missing token
    
    response = client.delete(f"/users/{user_id}/todos/{todo_id}")
    assert response.status_code == 403  # Forbidden due to missing token


def test_ownership_enforcement(client: TestClient):
    # Create tokens for two different users
    user1_id = "user1-id"
    user2_id = "user2-id"
    
    token1_data = {"sub": user1_id}
    token1 = create_access_token(token1_data)
    
    token2_data = {"sub": user2_id}
    token2 = create_access_token(token2_data)
    
    # User 1 tries to access User 2's todos (should be forbidden)
    response = client.get(f"/users/{user2_id}/todos",
                         headers={"Authorization": f"Bearer {token1}"})
    
    # Should return 403 Forbidden due to ownership enforcement
    # Or 404 Not Found if user doesn't exist in DB
    assert response.status_code in [403, 404]