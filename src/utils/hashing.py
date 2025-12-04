from passlib.context import CryptContext


pwd_scheme = CryptContext(schemes=["argon2"])

class hash():

    def hash_pwd(password : str) -> str:
        return pwd_scheme.hash(password)
    
    def verify(password : str, hash_pwd :str) :
        return pwd_scheme.verify(password, hash_pwd)
