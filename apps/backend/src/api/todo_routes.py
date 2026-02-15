from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from ..database.database import get_session
from ..models.todo import Todo, TodoCreate, TodoRead, TodoUpdate
from ..models.user import User
from ..middleware.jwt_middleware import JWTBearer
from ..middleware.ownership_middleware import ownership_check


router = APIRouter(prefix="/users/{user_id}")
oauth2_scheme = JWTBearer()


@router.get("/todos", response_model=List[TodoRead])
@ownership_check(user_id_path="user_id")
async def get_todos(user_id: str, session: Session = Depends(get_session)):
    # Get the authenticated user to ensure they exist
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Get todos for the user
    statement = select(Todo).where(Todo.owner_id == user_id)
    todos = session.exec(statement).all()
    return todos


@router.post("/todos", response_model=TodoRead)
@ownership_check(user_id_path="user_id")
async def create_todo(user_id: str, todo: TodoCreate, session: Session = Depends(get_session)):
    # Verify the user exists
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Create the new todo
    db_todo = Todo.model_validate(todo)
    db_todo.owner_id = user_id
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo


@router.get("/todos/{todo_id}", response_model=TodoRead)
@ownership_check(user_id_path="user_id")
async def get_todo(user_id: str, todo_id: str, session: Session = Depends(get_session)):
    # Verify the user exists
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Get the specific todo
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Verify the todo belongs to the user
    if str(todo.owner_id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: You can only access your own resources"
        )

    return todo


@router.put("/todos/{todo_id}", response_model=TodoRead)
@ownership_check(user_id_path="user_id")
async def update_todo(user_id: str, todo_id: str, todo_update: TodoUpdate, session: Session = Depends(get_session)):
    # Verify the user exists
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Get the specific todo
    db_todo = session.get(Todo, todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Verify the todo belongs to the user
    if str(db_todo.owner_id) != user_id:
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


@router.delete("/todos/{todo_id}")
@ownership_check(user_id_path="user_id")
async def delete_todo(user_id: str, todo_id: str, session: Session = Depends(get_session)):
    # Verify the user exists
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Get the specific todo
    db_todo = session.get(Todo, todo_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Verify the todo belongs to the user
    if str(db_todo.owner_id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: You can only access your own resources"
        )

    # Delete the todo
    session.delete(db_todo)
    session.commit()
    return {"message": "Todo deleted successfully"}