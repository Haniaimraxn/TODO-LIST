# API Reference for Todo Web App

## Authentication

### Register User
- **Endpoint**: `POST /auth/register`
- **Description**: Register a new user account
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "SecurePassword123",
    "password_confirm": "SecurePassword123",
    "first_name": "John",
    "last_name": "Doe"
  }
  ```
- **Response**: User object with ID, email, and basic profile info
- **Errors**: 400 (validation error), 409 (email already exists)

### Login User
- **Endpoint**: `POST /auth/login`
- **Description**: Authenticate user and return JWT token
- **Parameters**:
  - email: User's email address
  - password: User's password
- **Response**:
  ```json
  {
    "user": { /* user object */ },
    "access_token": "jwt-token-string",
    "token_type": "bearer",
    "expires_in": 1800
  }
  ```
- **Errors**: 401 (invalid credentials)

### Logout User
- **Endpoint**: `POST /auth/logout`
- **Description**: Invalidate JWT token
- **Headers**: Authorization: Bearer {token}
- **Response**: Success message
- **Errors**: 401 (invalid token)

## Todo Management (Requires Authentication)

### Get User's Todos
- **Endpoint**: `GET /users/{user_id}/todos`
- **Description**: Get all todos for the specified user
- **Headers**: Authorization: Bearer {token}
- **Path Parameters**:
  - user_id: ID of the user whose todos to retrieve
- **Query Parameters**:
  - status: Filter by status ('pending', 'in_progress', 'completed')
  - priority: Filter by priority ('low', 'medium', 'high')
  - limit: Max number of results (default: 20, max: 100)
  - offset: Number of results to skip (for pagination)
- **Response**: Array of todo objects
- **Errors**: 401 (unauthorized), 403 (forbidden), 404 (user not found)

### Create Todo
- **Endpoint**: `POST /users/{user_id}/todos`
- **Description**: Create a new todo for the specified user
- **Headers**: Authorization: Bearer {token}
- **Path Parameters**:
  - user_id: ID of the user to create the todo for
- **Request Body**:
  ```json
  {
    "title": "New Todo Item",
    "description": "Detailed description of the new todo",
    "status": "pending",
    "priority": "medium",
    "due_date": "2023-12-31T23:59:59Z"
  }
  ```
- **Response**: Created todo object
- **Errors**: 400 (validation error), 401 (unauthorized), 403 (forbidden), 404 (user not found)

### Get Specific Todo
- **Endpoint**: `GET /users/{user_id}/todos/{todo_id}`
- **Description**: Get a specific todo for the specified user
- **Headers**: Authorization: Bearer {token}
- **Path Parameters**:
  - user_id: ID of the user who owns the todo
  - todo_id: ID of the todo to retrieve
- **Response**: Todo object
- **Errors**: 401 (unauthorized), 403 (forbidden), 404 (user or todo not found)

### Update Todo
- **Endpoint**: `PUT /users/{user_id}/todos/{todo_id}`
- **Description**: Update a specific todo for the specified user
- **Headers**: Authorization: Bearer {token}
- **Path Parameters**:
  - user_id: ID of the user who owns the todo
  - todo_id: ID of the todo to update
- **Request Body**: Partial todo object with fields to update
- **Response**: Updated todo object
- **Errors**: 400 (validation error), 401 (unauthorized), 403 (forbidden), 404 (user or todo not found)

### Delete Todo
- **Endpoint**: `DELETE /users/{user_id}/todos/{todo_id}`
- **Description**: Delete a specific todo for the specified user
- **Headers**: Authorization: Bearer {token}
- **Path Parameters**:
  - user_id: ID of the user who owns the todo
  - todo_id: ID of the todo to delete
- **Response**: Success message
- **Errors**: 401 (unauthorized), 403 (forbidden), 404 (user or todo not found)

## Error Responses

All error responses follow this format:
```json
{
  "detail": "Error message"
}
```

### Common Error Codes
- 400: Bad Request - Invalid input data
- 401: Unauthorized - Invalid or missing authentication token
- 403: Forbidden - Access denied (ownership violation)
- 404: Not Found - Requested resource does not exist
- 409: Conflict - Resource already exists (e.g., duplicate email)
- 429: Too Many Requests - Rate limit exceeded