from fastapi import HTTPException, status, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt
from datetime import datetime
from ..config import settings
import os


# Initialize the HTTP Bearer security scheme
security = HTTPBearer()


async def get_current_user(authorization: HTTPAuthorizationCredentials = Security(security)):
    """
    Dependency to get the current user from the JWT token in the Authorization header.
    Returns the user_id if the token is valid, raises HTTPException otherwise.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Extract the token from the "Bearer <token>" format
        token = authorization.credentials
        
        # Decode the JWT token using the secret from environment variables
        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm]
        )
        
        # Extract user_id from the payload (stored as "sub" claim)
        user_id: str = payload.get("sub")
        
        if user_id is None:
            raise credentials_exception
        
        # Verify that the token hasn't expired
        exp = payload.get("exp")
        if exp and datetime.fromtimestamp(exp) < datetime.utcnow():
            raise credentials_exception
            
        return user_id
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.JWTError:
        raise credentials_exception
    except Exception:
        raise credentials_exception