from slowapi import Limiter
from slowapi.util import get_remote_address
from fastapi import FastAPI
from ..utils.token_utils import SECRET_KEY

# Initialize the limiter with a default limit of 100 requests per minute
limiter = Limiter(key_func=get_remote_address, default_limits=["100/minute"])

def add_rate_limiting(app: FastAPI):
    """
    Add rate limiting to the FastAPI application
    """
    app.state.limiter = limiter