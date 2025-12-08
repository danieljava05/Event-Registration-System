from fastapi import Request,status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from src.dependencies.userToken import decode_token
from fastapi.exceptions import HTTPException


class TokenBearer(HTTPBearer):
    
    def __init__(self, *, bearerFormat = None, scheme_name = None, description = None, auto_error = True):
        super().__init__(bearerFormat=bearerFormat, scheme_name=scheme_name, description=description, auto_error=auto_error)
    
    async def __call__(self, request : Request) -> HTTPAuthorizationCredentials | None:
        creds = await super().__call__(request)
        token = creds.credentials
        token_data = decode_token(token)
        

        if not self.validate_token(token):
            raise HTTPException(
                status_code= status.HTTP_403_FORBIDDEN,
                detail = "Invalid or refresh token"
            )  
        self.verify_token_data(token_data)
            

        return token_data
    
    
    def validate_token(self, token: str) -> bool:
        token_data = decode_token(token)
        return True if token_data is not None else False
    
    def verify_token_data(self, token_data ):
        raise NotImplementedError("Please Override this method")


class AccessTokenBearer(TokenBearer):
    
    def verify_token_data(self, token_data : dict):
        if token_data and token_data['refresh']:
            raise HTTPException(
                status_code= status.HTTP_403_FORBIDDEN,
                detail = "Provide an access token"
            )
        
class RefreshTokenBearer(TokenBearer):
    def verify_token_data(self, token_data : dict):
        if token_data and not token_data['refresh'] :
            raise HTTPException(
                status_code= status.HTTP_403_FORBIDDEN,
                detail = "Provide a refresh token"
            )