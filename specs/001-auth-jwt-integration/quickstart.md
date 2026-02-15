# Quickstart Guide: JWT Authentication Integration for Todo Web App

## Overview
This guide provides a quick setup for developers to get the JWT-authenticated Todo Web App running locally.

## Prerequisites
- Node.js 18+ (for frontend)
- Python 3.11+ (for backend)
- PostgreSQL (or Neon Postgres account)
- pnpm package manager (recommended)
- Better Auth account/config (for authentication service)

## Local Development Setup

### 1. Clone and Initialize Repository
```bash
git clone <repository-url>
cd <repository-name>
pnpm install  # Install dependencies for both frontend and backend
```

### 2. Environment Variables
Create a `.env` file in the root directory with the following variables:

```env
# Backend (FastAPI) Environment Variables
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
BETTER_AUTH_SECRET=your-super-secret-jwt-key-here
BETTER_AUTH_URL=http://localhost:3000

# Frontend (Next.js) Environment Variables
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
```

### 3. Database Setup
```bash
# Navigate to backend directory
cd apps/backend

# Run database migrations
python -m alembic upgrade head
```

### 4. Start Development Servers

#### Terminal 1 - Backend (FastAPI):
```bash
cd apps/backend
python -m uvicorn src.main:app --reload --port 8000
```

#### Terminal 2 - Frontend (Next.js):
```bash
cd apps/frontend
pnpm dev
```

The application will be available at `http://localhost:3000`

## Key Features Walkthrough

### 1. User Registration
- Navigate to `/register` to create a new account
- Enter valid email and password (with required complexity)
- System creates user and issues JWT token in httpOnly cookie

### 2. User Login
- Navigate to `/login` to sign in
- Enter registered email and password
- System validates credentials and issues JWT token in httpOnly cookie

### 3. Todo Operations
- Once logged in, navigate to `/dashboard` or `/todos`
- Create, view, update, and delete todos
- All API requests automatically include JWT token in Authorization header

### 4. Protected Routes
- All routes under `/api/users/{user_id}/*` require valid JWT
- System extracts user_id from JWT and enforces ownership
- Unauthorized requests return 401 status

## API Endpoints

### Authentication Endpoints
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Authenticate user and return JWT
- `POST /api/auth/logout` - Invalidate JWT token
- `POST /api/auth/forgot-password` - Initiate password reset
- `POST /api/auth/reset-password` - Reset user password

### Todo Endpoints (require authentication)
- `GET /api/users/{user_id}/todos` - Get user's todos
- `POST /api/users/{user_id}/todos` - Create new todo
- `GET /api/users/{user_id}/todos/{todo_id}` - Get specific todo
- `PUT /api/users/{user_id}/todos/{todo_id}` - Update specific todo
- `DELETE /api/users/{user_id}/todos/{todo_id}` - Delete specific todo

## JWT Token Handling

### Frontend
- JWT tokens are stored in httpOnly cookies for security
- API client automatically attaches `Authorization: Bearer <token>` header
- Tokens expire after 15-30 minutes (configurable)

### Backend
- JWT middleware verifies token authenticity using `BETTER_AUTH_SECRET`
- User ID is extracted from token and compared with requested user ID
- Requests with invalid/missing tokens return 401 Unauthorized

## Troubleshooting

### Common Issues
1. **Database Connection Error**: Verify `DATABASE_URL` is correct
2. **JWT Verification Fails**: Ensure `BETTER_AUTH_SECRET` matches between frontend and backend
3. **CORS Issues**: Check that frontend and backend URLs are properly configured
4. **Rate Limiting**: API requests are limited to 100 per minute per IP/user

### Debugging Tips
- Check browser's developer tools for network errors
- Verify JWT token is present in httpOnly cookie after login
- Confirm user_id in JWT matches the requested resource's owner