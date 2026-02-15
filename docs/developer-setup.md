# Developer Setup Guide for Todo Web App

## Prerequisites

Before you begin, ensure you have the following installed:

- Node.js 18+ (for frontend)
- Python 3.11+ (for backend)
- PostgreSQL (or Neon Postgres account)
- pnpm package manager (recommended)
- Git

## Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Install Dependencies

#### Frontend Dependencies

```bash
cd apps/frontend
npm install
# or
pnpm install
```

#### Backend Dependencies

```bash
cd apps/backend
pip install -r requirements.txt
```

### 3. Environment Configuration

#### Create Environment Files

Create the following environment files with appropriate values:

**Root Directory (.env.example as template):**
```env
# Backend (FastAPI) Environment Variables
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
BETTER_AUTH_SECRET=your-super-secret-jwt-key-here
BETTER_AUTH_URL=http://localhost:3000

# Frontend (Next.js) Environment Variables
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
```

**Frontend (.env.local.example as template):**
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
```

**Backend (.env.example as template):**
```env
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
BETTER_AUTH_SECRET=your-super-secret-jwt-key-here
BETTER_AUTH_URL=http://localhost:3000
```

### 4. Database Setup

#### Run Migrations

```bash
cd apps/backend
python -m alembic upgrade head
```

#### Alternative: Initialize Database from Scratch

If you need to initialize the database from scratch:

```bash
cd apps/backend
python -m alembic revision --autogenerate -m "Initial migration"
python -m alembic upgrade head
```

### 5. Running the Application

#### Development Mode

##### Terminal 1 - Backend (FastAPI):

```bash
cd apps/backend
python -m uvicorn src.main:app --reload --port 8000
```

##### Terminal 2 - Frontend (Next.js):

```bash
cd apps/frontend
npm run dev
# or
pnpm dev
```

The frontend will be available at `http://localhost:3000` and the backend API at `http://localhost:8000`.

### 6. Testing

#### Backend Tests

```bash
cd apps/backend
pytest
```

#### Frontend Tests

```bash
cd apps/frontend
npm run test
# or
pnpm test
```

### 7. Building for Production

#### Backend

```bash
cd apps/backend
# Make sure dependencies are installed
pip install -r requirements.txt
# Run the application
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000
```

#### Frontend

```bash
cd apps/frontend
npm run build
npm run start
# or
pnpm build
pnpm start
```

## Architecture Overview

### Frontend (Next.js)

- **Pages**: Located in `apps/frontend/src/pages/`
- **Components**: Located in `apps/frontend/src/components/`
- **Services**: Located in `apps/frontend/src/services/`
- **Utilities**: Located in `apps/frontend/src/utils/`
- **API Client**: Located in `apps/frontend/src/lib/api-client.ts`

### Backend (FastAPI)

- **API Routes**: Located in `apps/backend/src/api/`
- **Models**: Located in `apps/backend/src/models/`
- **Middleware**: Located in `apps/backend/src/middleware/`
- **Utilities**: Located in `apps/backend/src/utils/`
- **Database**: Located in `apps/backend/src/database/`

## Key Features

### Authentication
- JWT-based authentication using Better Auth
- Secure token storage in httpOnly cookies
- Automatic token attachment to API requests
- 30-minute token expiration (configurable)

### Todo Management
- Full CRUD operations for todos
- Ownership enforcement (users can only access their own todos)
- Filtering and pagination support
- Status and priority tracking

### Security
- Rate limiting (100 requests per minute per user/IP)
- Password complexity validation (8+ chars, mixed case, numbers)
- Input validation and sanitization
- Proper error handling without information leakage

## Troubleshooting

### Common Issues

1. **Database Connection Error**: Verify `DATABASE_URL` is correct in your environment variables
2. **JWT Verification Fails**: Ensure `BETTER_AUTH_SECRET` matches between frontend and backend
3. **CORS Issues**: Check that frontend and backend URLs are properly configured
4. **Rate Limiting**: API requests are limited to 100 per minute per IP/user

### Debugging Tips

- Check browser's developer tools for network errors
- Verify JWT token is present in httpOnly cookie after login
- Confirm user_id in JWT matches the requested resource's owner
- Check application logs for backend errors