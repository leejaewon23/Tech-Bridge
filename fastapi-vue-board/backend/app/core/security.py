import hashlib
import secrets
from datetime import datetime, timedelta
from jose import jwt, JWTError
from passlib.context import CryptContext
from app.core.config import settings
                
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=12, bcrypt__truncate_error=False)                              

def hash_password(password: str) -> str:                                                       
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)
                                                                                                
def create_access_token(data: dict) -> str:
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)       
    return jwt.encode({**data, "exp": expire, "type": "access"}, settings.SECRET_KEY,          
settings.ALGORITHM)                                                                            
                                                                                                
def create_refresh_token(data: dict) -> str:                                                   
    expire = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    return jwt.encode({**data, "exp": expire, "type": "refresh"}, settings.SECRET_KEY,
settings.ALGORITHM)                                                                            

def decode_token(token: str) -> dict:
    return jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])


def generate_reset_token() -> str:
    """암호학적으로 안전한 평문 토큰 생성 (클라이언트에게 전달하는 값)"""
    return secrets.token_urlsafe(32)


def hash_reset_token(token: str) -> str:
    """평문 토큰을 SHA-256으로 해시 (DB에 저장하는 값)
    
    bcrypt 대신 SHA-256 사용 이유:
    - 토큰은 이미 충분한 엔트로피(256-bit)를 가진 랜덤값
    - 조회 시 인덱스 검색이 필요하므로 빠른 해시 함수 사용
    """
    return hashlib.sha256(token.encode()).hexdigest()