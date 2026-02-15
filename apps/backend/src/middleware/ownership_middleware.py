from fastapi import Request, HTTPException, status
from functools import wraps
from typing import Callable, Dict, Any


def ownership_check(user_id_path: str = "user_id"):
    """
    Middleware to check if the authenticated user owns the requested resource.

    Args:
        user_id_path: The path parameter name containing the user ID to check against
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Extract request object from kwargs or positional args
            request = None
            if 'request' in kwargs:
                request = kwargs['request']
            else:
                # Look for request in positional args
                for arg in args:
                    if isinstance(arg, Request):
                        request = arg
                        break

            if not request:
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail="Request object not found"
                )

            # Get the authenticated user ID from the request state
            authenticated_user_id = getattr(request.state, 'user_id', None)

            if not authenticated_user_id:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Not authenticated"
                )

            # Get the requested user ID from path parameters
            requested_user_id = kwargs.get(user_id_path)

            # If the path parameter isn't in kwargs, try to get it from request path_params
            if not requested_user_id and hasattr(request, 'path_params'):
                requested_user_id = request.path_params.get(user_id_path)

            if not requested_user_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Missing {user_id_path} parameter"
                )

            # Compare the authenticated user ID with the requested user ID
            if authenticated_user_id != requested_user_id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Access denied: You can only access your own resources"
                )

            # If ownership check passes, proceed with the original function
            return await func(*args, **kwargs)

        return wrapper
    return decorator