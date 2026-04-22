from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List

class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    role: str
    is_active: bool
    bio: Optional[str] = None
    profile_image: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class UserProfileResponse(BaseModel):
    id: int
    email: str
    username: str
    role: str
    is_active: bool
    profile_image: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class PostSummaryResponse(BaseModel):
    id: int
    title: str
    created_at: datetime

    class Config:
        from_attributes = True

class CommentSummaryResponse(BaseModel):
    id: int
    content: str
    post_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ActivityResponse(BaseModel):
    posts: List[PostSummaryResponse]
    comments: List[CommentSummaryResponse]

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class FindIdRequest(BaseModel):
    username: str

class FindPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str          # /find-password에서 발급받은 재설정 토큰
    new_password: str

class UpdateProfileRequest(BaseModel):
    username: Optional[str] = None
    bio: Optional[str] = None

class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str

class DeleteAccountRequest(BaseModel):
    password: str


