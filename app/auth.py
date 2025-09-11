from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import os

security = HTTPBearer()

# Simple API key authentication
VALID_API_KEYS = {
    "api_key_1": {
        "user_id": "user_001",
        "user_name": "John Doe",
        "user_email": "john@example.com"
    },
    "api_key_2": {
        "user_id": "user_002", 
        "user_name": "Jane Smith",
        "user_email": "jane@example.com"
    }
}

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    api_key = credentials.credentials
    
    if api_key not in VALID_API_KEYS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return VALID_API_KEYS[api_key]