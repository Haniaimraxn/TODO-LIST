# Todo Web App with JWT Authentication

A full-stack Todo application featuring JWT-based authentication using Better Auth, Next.js frontend, and FastAPI backend with SQLModel.

## Features

- User authentication (signup/login/logout)
- JWT-based secure authentication
- Todo management (create, read, update, delete)
- Task completion toggling
- User-specific data isolation
- Rate limiting (100 requests per minute)

## Tech Stack

- **Frontend**: Next.js 14+, React 18+, TypeScript
- **Backend**: FastAPI 0.104+, Python 3.11+
- **Database**: PostgreSQL with SQLModel ORM
- **Authentication**: Better Auth with JWT
- **Styling**: Tailwind CSS

## How to Run the App

### Prerequisites

- Node.js 18+
- Python 3.11+
- PostgreSQL database (or Neon Postgres account)

### Setup

1. Clone the repository
2. Install dependencies:

```bash
# For frontend
cd apps/frontend
npm install

# For backend
cd apps/backend
pip install -r requirements.txt
```

### Environment Variables

Create `.env` files in both frontend and backend with the following variables:

**Backend (.env)**:
```env
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
BETTER_AUTH_SECRET=your-very-long-random-secret-here-make-sure-it-is-at-least-64-chars-long
BETTER_AUTH_URL=http://localhost:3000
```

**Frontend (.env.local)**:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
```

### Running the Application

1. **Start the backend**:
```bash
cd apps/backend
uvicorn src.main:app --reload --port 8000
```

2. **Start the frontend**:
```bash
cd apps/frontend
npm run dev
```

3. **Visit the application**:
Open your browser and go to `http://localhost:3000`

## Test Flow

1. **Signup/Login**: Navigate to `/signup` or `/login` to create an account or log in
2. **Dashboard**: Go to `/dashboard` to access your personal dashboard
3. **Add Task**: Click "Add Task" button to create a new task using the form
4. **Manage Tasks**: View your tasks in the list, toggle completion status, or delete tasks
5. **Sign Out**: Use the "Sign out" button to log out of the application

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Authenticate user and return JWT
- `POST /api/auth/logout` - Logout user and invalidate JWT

### Tasks
- `GET /api/tasks/` - Get all tasks for the authenticated user
- `POST /api/tasks/` - Create a new task for the authenticated user
- `GET /api/tasks/{task_id}` - Get a specific task
- `PUT /api/tasks/{task_id}` - Update a specific task
- `DELETE /api/tasks/{task_id}` - Delete a specific task
- `PATCH /api/tasks/{task_id}/complete` - Toggle task completion status

## Environment Variables Needed

- `BETTER_AUTH_SECRET`: Secret key for JWT signing (should be the same in both frontend & backend)
- `DATABASE_URL`: Connection string for the PostgreSQL database (Neon Postgres recommended)

## Troubleshooting

- **If getting 401 errors**: Check that the authentication token is properly stored in cookies (inspect using browser dev tools)
- **If tasks are not showing**: Check the browser console for API errors or verify that the backend is running
- **Database connection issues**: Ensure your PostgreSQL server is running and the DATABASE_URL is correctly configured
- **CORS issues**: Make sure both frontend and backend are configured to allow the appropriate origins

## Security Features

- JWT tokens with httpOnly cookies for secure storage
- User ownership enforcement - users can only access their own data
- Rate limiting to prevent abuse (100 requests per minute)
- Password complexity validation
- Input validation and sanitization

## Project Structure

```
apps/
├── frontend/          # Next.js application
│   ├── src/
│   │   ├── components/ # Reusable UI components
│   │   ├── lib/        # Utilities and API clients
│   │   ├── pages/      # Next.js pages
│   │   └── services/   # Service layer
│   └── package.json
└── backend/           # FastAPI application
    ├── src/
    │   ├── api/        # API route definitions
    │   ├── database/   # Database configuration
    │   ├── middleware/ # Authentication and other middleware
    │   ├── models/     # SQLModel definitions
    │   └── utils/      # Utility functions
    └── requirements.txt
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

This project is licensed under the MIT License.