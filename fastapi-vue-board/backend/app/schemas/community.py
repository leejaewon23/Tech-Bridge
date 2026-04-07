from pydantic import BaseModel, computed_field
from datetime import datetime
from typing import List, Optional


# ─────────────────────────────────────────
# 커뮤니티 게시글
# ─────────────────────────────────────────

class CommunityCreate(BaseModel):
    title: str
    content: Optional[str] = None
    category: str
    is_anonymous: bool = False


class CommunityRead(BaseModel):
    id: int
    title: str
    content: Optional[str] = None
    category: str
    is_anonymous: bool
    owner_id: Optional[int] = None   # 익명이면 None
    created_at: datetime
    updated_at: Optional[datetime] = None
    like_count: int = 0              # 라우터에서 계산해서 넣거나 프로퍼티로 처리
    comment_count: int = 0

    class Config:
        from_attributes = True


# ─────────────────────────────────────────
# 댓글 + 대댓글
# ─────────────────────────────────────────

class CommunityCommentCreate(BaseModel):
    content: str
    is_anonymous: bool = False
    parent_id: Optional[int] = None  # None이면 댓글, 값 있으면 대댓글


class CommunityCommentRead(BaseModel):
    id: int
    community_id: int
    user_id: Optional[int] = None    # 익명이면 None
    content: str
    is_anonymous: bool
    parent_id: Optional[int] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    like_count: int = 0
    replies: List["CommunityCommentRead"] = []  # 대댓글 목록 (재귀)

    class Config:
        from_attributes = True


# 재귀 모델 참조 해결
CommunityCommentRead.model_rebuild()