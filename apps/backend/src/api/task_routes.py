from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from ..database.database import engine
from ..models.todo import Todo, TodoCreate, TodoRead, TodoUpdate
from ..middleware.jwt_auth import get_current_user
from ..models.user import User

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


@router.get("/", response_model=List[TodoRead])
async def list_tasks(current_user_id: str = Depends(get_current_user)):
    """List all tasks of the current user"""
    with Session(engine) as session:
        # Get the authenticated user to ensure they exist
        user = session.get(User, current_user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        # Get todos for the current user
        statement = select(Todo).where(Todo.owner_id == current_user_id)
        todos = session.exec(statement).all()
        return todos


@router.post("/", response_model=TodoRead)
async def create_task(todo: TodoCreate, current_user_id: str = Depends(get_current_user)):
    """Create a new task for the current user"""
    with Session(engine) as session:
        # Verify the user exists
        user = session.get(User, current_user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        # Check for duplicate title within the user's tasks (FR-015)
        existing_task = session.exec(
            select(Todo).where(
                Todo.owner_id == current_user_id,
                Todo.title == todo.title
            )
        ).first()
        
        if existing_task:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="A task with this title already exists for your account"
            )

        # Create the new todo with the current user as owner
        db_todo = Todo.model_validate(todo)
        db_todo.owner_id = current_user_id
        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)
        return db_todo


@router.get("/{task_id}", response_model=TodoRead)
async def get_task(task_id: str, current_user_id: str = Depends(get_current_user)):
    """Get a specific task, checking ownership"""
    with Session(engine) as session:
        # Get the specific todo
        todo = session.get(Todo, task_id)
        if not todo:
            raise HTTPException(status_code=404, detail="Task not found")

        # Verify the todo belongs to the current user
        if str(todo.owner_id) != current_user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: You can only access your own resources"
            )

        return todo


@router.put("/{task_id}", response_model=TodoRead)
async def update_task(task_id: str, todo_update: TodoUpdate, current_user_id: str = Depends(get_current_user)):
    """Update a task, checking ownership"""
    with Session(engine) as session:
        # Get the specific todo
        db_todo = session.get(Todo, task_id)
        if not db_todo:
            raise HTTPException(status_code=404, detail="Task not found")

        # Verify the todo belongs to the current user
        if str(db_todo.owner_id) != current_user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: You can only access your own resources"
            )

        # Update the todo
        todo_data = todo_update.model_dump(exclude_unset=True)
        for key, value in todo_data.items():
            setattr(db_todo, key, value)

        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)
        return db_todo


@router.delete("/{task_id}")
async def delete_task(task_id: str, current_user_id: str = Depends(get_current_user)):
    """Delete a task, checking ownership"""
    with Session(engine) as session:
        # Get the specific todo
        db_todo = session.get(Todo, task_id)
        if not db_todo:
            raise HTTPException(status_code=404, detail="Task not found")

        # Verify the todo belongs to the current user
        if str(db_todo.owner_id) != current_user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: You can only access your own resources"
            )

        # Delete the todo
        session.delete(db_todo)
        session.commit()
        return {"message": "Task deleted successfully"}


@router.patch("/{task_id}/complete")
async def toggle_task_completion(task_id: str, current_user_id: str = Depends(get_current_user)):
    """Toggle the completion status of a task"""
    with Session(engine) as session:
        # Get the specific todo
        db_todo = session.get(Todo, task_id)
        if not db_todo:
            raise HTTPException(status_code=404, detail="Task not found")

        # Verify the todo belongs to the current user
        if str(db_todo.owner_id) != current_user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: You can only access your own resources"
            )

        # Toggle the completion status (changing status between pending/completed)
        if db_todo.status == "completed":
            db_todo.status = "pending"
        else:
            db_todo.status = "completed"

        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)
        return {"id": db_todo.id, "status": db_todo.status}