from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from .api.auth_routes import router as auth_router
from .api.todo_routes import router as todo_router
from .api.task_routes import router as task_router  # Import the new task routes
from .database.database import engine
from .models import user, todo  # Import models to register them
from .middleware.rate_limit_middleware import add_rate_limiting
from .middleware.jwt_auth import get_current_user  # Import the JWT auth dependency
import os

# Create tables
user.SQLModel.metadata.create_all(bind=engine)

def create_app():
    app = FastAPI(
        title="Todo API",
        description="API for the Todo Web App with JWT Authentication",
        version="1.0.0"
    )

    # Add rate limiting
    add_rate_limiting(app)

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, replace with specific origins
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
    app.include_router(todo_router, prefix="/api", tags=["Todos"])
    app.include_router(task_router, tags=["Tasks"])  # Include the new task routes

    # Example of using the JWT auth dependency:
    # @app.get("/api/tasks", dependencies=[Depends(get_current_user)])
    
    @app.get("/")
    def read_root():
        return {"message": "Welcome to the Todo API"}

    return app


app = create_app()