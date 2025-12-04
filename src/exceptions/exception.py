from fastapi.exceptions import HTTPException
from fastapi import status



class handler():

    async def execption_func():
        credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
        return credentials_exception