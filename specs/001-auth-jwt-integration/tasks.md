# Implementation Tasks: JWT Authentication Integration for Todo Web App

## Overview
This document breaks down the implementation of JWT Authentication Integration for the Todo Web App into specific, actionable tasks. Each task corresponds to a specific file or functionality that needs to be implemented.

## Task Categories
- **SETUP**: Environment and project structure setup
- **CONFIG**: Configuration and dependency management
- **MODEL**: Data model implementation
- **AUTH**: Authentication-related functionality
- **API**: API endpoint implementation
- **SECURITY**: Security measures and middleware
- **TEST**: Testing implementation
- **DOC**: Documentation

## Tasks

### Phase 1: Environment & Config Setup

**Task 1.1 [SETUP]**: Initialize monorepo structure
- **ID**: 1.1
- **Description**: Create the basic monorepo structure with frontend and backend directories
- **Files**:
  - apps/frontend/
  - apps/backend/
- **Status**: [X] Completed
- **Dependencies**: None
- **Priority**: High

**Task 1.2 [CONFIG]**: Set up shared environment variables
- **ID**: 1.2
- **Description**: Configure environment variables including BETTER_AUTH_SECRET
- **Files**:
  - .env.example
  - apps/frontend/.env.local.example
  - apps/backend/.env.example
- **Status**: [X] Completed
- **Dependencies**: Task 1.1
- **Priority**: High

**Task 1.3 [CONFIG]**: Initialize frontend project with Next.js
- **ID**: 1.3
- **Description**: Set up Next.js project with necessary dependencies
- **Files**:
  - apps/frontend/package.json
  - apps/frontend/next.config.js
  - apps/frontend/tsconfig.json
- **Status**: [X] Completed
- **Dependencies**: Task 1.1
- **Priority**: High

**Task 1.4 [CONFIG]**: Initialize backend project with FastAPI and SQLModel
- **ID**: 1.4
- **Description**: Set up FastAPI project with SQLModel and necessary dependencies
- **Files**:
  - apps/backend/requirements.txt
  - apps/backend/src/__init__.py
- **Status**: [X] Completed
- **Dependencies**: Task 1.1
- **Priority**: High

### Phase 2: Authentication Implementation

**Task 2.1 [AUTH]**: Install and configure Better Auth in frontend
- **ID**: 2.1
- **Description**: Set up Better Auth client with JWT plugin in Next.js frontend
- **Files**:
  - apps/frontend/package.json (add better-auth)
  - apps/frontend/src/lib/auth.ts
  - apps/frontend/src/components/AuthProvider.tsx
- **Status**: [X] Completed
- **Dependencies**: Task 1.3
- **Priority**: High

**Task 2.2 [AUTH]**: Implement JWT storage in httpOnly cookies
- **ID**: 2.2
- **Description**: Configure JWT to be stored in httpOnly cookies with 15-30 min expiry
- **Files**:
  - apps/frontend/src/lib/auth.ts
  - apps/frontend/src/pages/api/auth/[...auth].ts
- **Status**: [X] Completed
- **Dependencies**: Task 2.1
- **Priority**: High

**Task 2.3 [SECURITY]**: Create JWT verification middleware in FastAPI
- **ID**: 2.3
- **Description**: Implement middleware to verify JWT tokens using BETTER_AUTH_SECRET
- **Files**:
  - apps/backend/src/middleware/jwt_middleware.py
  - apps/backend/src/utils/token_utils.py
- **Status**: [X] Completed
- **Dependencies**: Task 1.4
- **Priority**: High

**Task 2.4 [SECURITY]**: Implement ownership enforcement in backend
- **ID**: 2.4
- **Description**: Create middleware to extract user_id from JWT and enforce ownership on /api/{user_id}/... routes
- **Files**:
  - apps/backend/src/middleware/ownership_middleware.py
  - apps/backend/src/models/user.py
- **Status**: [X] Completed
- **Dependencies**: Task 2.3
- **Priority**: High

### Phase 3: Data Model Implementation

**Task 3.1 [MODEL]**: Define SQLModel User entity
- **ID**: 3.1
- **Description**: Create User model with required fields and validation based on data-model.md
- **Files**:
  - apps/backend/src/models/user.py
- **Status**: [X] Completed
- **Dependencies**: Task 1.4
- **Priority**: High

**Task 3.2 [MODEL]**: Define SQLModel Todo entity
- **ID**: 3.2
- **Description**: Create Todo model with required fields, relationships, and validation based on data-model.md
- **Files**:
  - apps/backend/src/models/todo.py
- **Status**: [X] Completed
- **Dependencies**: Task 3.1
- **Priority**: High

**Task 3.3 [MODEL]**: Implement database configuration and migrations
- **ID**: 3.3
- **Description**: Set up database connection, session management, and Alembic migrations
- **Files**:
  - apps/backend/src/database/database.py
  - apps/backend/alembic.ini
  - apps/backend/alembic/env.py
  - apps/backend/alembic/versions/001_initial_migration.py
- **Status**: [X] Completed
- **Dependencies**: Task 3.1, Task 3.2
- **Priority**: High

### Phase 4: API Implementation

**Task 4.1 [API]**: Create authentication API endpoints
- **ID**: 4.1
- **Description**: Implement register, login, logout, and password reset endpoints
- **Files**:
  - apps/backend/src/api/auth_routes.py
- **Status**: [X] Completed
- **Dependencies**: Task 2.3, Task 3.1
- **Priority**: High

**Task 4.2 [API]**: Create protected Todo API endpoints
- **ID**: 4.2
- **Description**: Implement CRUD operations for todos with ownership enforcement
- **Files**:
  - apps/backend/src/api/todo_routes.py
- **Status**: [X] Completed
- **Dependencies**: Task 2.4, Task 3.2, Task 4.1
- **Priority**: High

### Phase 5: Frontend Implementation

**Task 5.1 [AUTH]**: Create login and registration pages
- **ID**: 5.1
- **Description**: Implement UI for user authentication flows
- **Files**:
  - apps/frontend/src/pages/login.tsx
  - apps/frontend/src/pages/register.tsx
- **Status**: [X] Completed
- **Dependencies**: Task 2.2
- **Priority**: High

**Task 5.2 [API]**: Implement API client with JWT handling
- **ID**: 5.2
- **Description**: Create API client that automatically attaches Authorization headers
- **Files**:
  - apps/frontend/src/lib/api-client.ts
- **Status**: [X] Completed
- **Dependencies**: Task 2.2
- **Priority**: High

**Task 5.3 [API]**: Create Todo management UI
- **ID**: 5.3
- **Description**: Implement UI for creating, viewing, updating, and deleting todos
- **Files**:
  - apps/frontend/src/pages/dashboard.tsx
  - apps/frontend/src/components/TodoList.tsx
  - apps/frontend/src/components/TodoForm.tsx
- **Status**: [X] Completed
- **Dependencies**: Task 5.2
- **Priority**: High

### Phase 6: Security & Validation

**Task 6.1 [SECURITY]**: Implement rate limiting middleware
- **ID**: 6.1
- **Description**: Add rate limiting to API endpoints (100 requests per minute)
- **Files**:
  - apps/backend/src/middleware/rate_limit_middleware.py
- **Status**: [X] Completed
- **Dependencies**: Task 1.4
- **Priority**: Medium

**Task 6.2 [SECURITY]**: Add password complexity validation
- **ID**: 6.2
- **Description**: Implement validation for passwords (8 chars, mixed case, numbers)
- **Files**:
  - apps/backend/src/utils/validation.py
  - apps/frontend/src/utils/validation.ts
- **Status**: [X] Completed
- **Dependencies**: Task 3.1
- **Priority**: Medium

### Phase 7: Testing

**Task 7.1 [TEST]**: Write unit tests for authentication
- **ID**: 7.1
- **Description**: Create unit tests for authentication functions and middleware
- **Files**:
  - apps/backend/tests/test_auth.py
  - apps/frontend/tests/test-auth-utils.ts
- **Status**: [X] Completed
- **Dependencies**: Task 4.1
- **Priority**: Medium

**Task 7.2 [TEST]**: Write integration tests for API endpoints
- **ID**: 7.2
- **Description**: Create integration tests for protected API endpoints
- **Files**:
  - apps/backend/tests/test_todo_api.py
- **Status**: [X] Completed
- **Dependencies**: Task 4.2
- **Priority**: Medium

### Phase 8: Bug Fixes

**Task 8.1 [BUGFIX]**: Fix undefined email property error on login page
- **ID**: 8.1
- **Description**: Fix "Cannot read properties of undefined (reading 'email')" error by implementing proper session/user state handling with optional chaining and loading state checks
- **Files**:
  - apps/frontend/src/pages/login.tsx
- **Status**: [X] Completed
- **Dependencies**: Task 5.1
- **Priority**: High

### Phase 8: Bug Fixes

**Task 8.2 [BUGFIX]**: Fix Better Auth client initialization error
- **ID**: 8.2
- **Description**: Fix "initClient is not a function" error by using the correct Better Auth client API (createAuthClient instead of initClient)
- **Files**:
  - apps/frontend/src/services/auth-service.ts
- **Status**: [X] Completed
- **Dependencies**: Task 2.1
- **Priority**: High

**Task 8.3 [BUGFIX]**: Fix undefined email property access error
- **ID**: 8.3
- **Description**: Fix "Cannot read properties of undefined (reading 'email')" error by properly handling undefined user state in dashboard component
- **Files**:
  - apps/frontend/src/pages/dashboard.tsx
- **Status**: [X] Completed
- **Dependencies**: Task 5.1
- **Priority**: High

### Phase 9: Bug Fixes

**Task 9.1 [BUGFIX]**: Fix backend server startup issues
- **ID**: 9.1
- **Description**: Fix missing dependencies and database configuration issues that prevented the backend server from starting
- **Files**:
  - apps/backend/requirements.txt
  - apps/backend/src/database/database.py
  - apps/backend/src/middleware/rate_limit_middleware.py
- **Status**: [X] Completed
- **Dependencies**: Task 1.4
- **Priority**: High

**Task 9.2 [BUGFIX]**: Update frontend API URL to match backend server port
- **ID**: 9.2
- **Description**: Update frontend environment configuration to point to the correct backend server port (8001 instead of 8000)
- **Files**:
  - apps/frontend/.env.local.example
- **Status**: [X] Completed
- **Dependencies**: Task 5.2
- **Priority**: High

**Task 9.3 [BUGFIX]**: Update Better Auth client configuration to use correct backend URL
- **ID**: 9.3
- **Description**: Update the Better Auth client configuration to point to the correct backend server URL (8001) for authentication requests
- **Files**:
  - apps/frontend/src/lib/auth.ts
- **Status**: [X] Completed
- **Dependencies**: Task 2.1
- **Priority**: High

### Phase 10: Bug Fixes

**Task 10.1 [BUGFIX]**: Fix undefined email property access error on login page
- **ID**: 10.1
- **Description**: Fix "Cannot read properties of undefined (reading 'email')" error by properly handling undefined session state in login component
- **Files**:
  - apps/frontend/src/pages/login.tsx
- **Status**: [X] Completed
- **Dependencies**: Task 5.1
- **Priority**: High

### Phase 11: Bug Fixes

**Task 11.1 [BUGFIX]**: Fix API client token retrieval issue
- **ID**: 11.1
- **Description**: Fix "Cannot read properties of undefined (reading 'email')" error by improving token retrieval in API client to handle different possible storage keys
- **Files**:
  - apps/frontend/src/lib/api-client.ts
- **Status**: [X] Completed
- **Dependencies**: Task 5.2
- **Priority**: High

### Phase 12: Bug Fixes

**Task 12.1 [BUGFIX]**: Update API client to use correct backend server URL
- **ID**: 12.1
- **Description**: Update API client configuration to point to the correct backend server URL (8001) to prevent undefined property errors
- **Files**:
  - apps/frontend/src/lib/api-client.ts
- **Status**: [X] Completed
- **Dependencies**: Task 5.2
- **Priority**: High

**Task 12.2 [BUGFIX]**: Create local environment configuration
- **ID**: 12.2
- **Description**: Create .env.local file with correct environment variables to ensure proper API communication
- **Files**:
  - apps/frontend/.env.local
- **Status**: [X] Completed
- **Dependencies**: Task 5.2
- **Priority**: High

### Phase 13: Documentation

**Task 13.1 [DOC]**: Update API documentation
- **ID**: 13.1
- **Description**: Document all API endpoints with request/response examples
- **Files**:
  - docs/api-reference.md
- **Status**: [X] Completed
- **Dependencies**: Task 4.2
- **Priority**: Low

**Task 13.2 [DOC]**: Create developer setup guide
- **ID**: 13.2
- **Description**: Document the setup process for new developers
- **Files**:
  - docs/developer-setup.md
- **Status**: [X] Completed
- **Dependencies**: Task 1.4
- **Priority**: Low