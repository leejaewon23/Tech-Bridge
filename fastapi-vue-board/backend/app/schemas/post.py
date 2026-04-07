from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# 공통 속성
class PostBase(BaseModel):
    title: str
    content: str
    job_category: Optional[str] = None
    region: Optional[str] = None

# 1. 생성할 때 받는 데이터
class PostCreate(PostBase):
    pass

# 2. 수정할 때 받는 데이터 (모든 필드가 선택적)
class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    job_category: Optional[str] = None
    region: Optional[str] = None

# 3. 응답할 때 보내주는 데이터
class PostResponse(PostBase):
    id: int
    author_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True