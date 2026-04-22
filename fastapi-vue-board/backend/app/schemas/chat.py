from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from app.models.chat import RoomType

# ── 채팅방 생성 요청
class ChatRoomCreate(BaseModel):
    name: Optional[str] = None          # 그룹 채팅방 이름 (1:1은 생략)
    type: RoomType = RoomType.direct
    member_ids: List[int]               # 초대할 상대방 user_id 목록

# ── 참여자 응답
class ChatMemberResponse(BaseModel):
    user_id: int
    joined_at: datetime

    class Config:
        from_attributes = True

# ── 채팅방 응답
class ChatRoomResponse(BaseModel):
    id: int
    name: Optional[str]
    type: RoomType
    created_by: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True

# ── 메시지 응답
class ChatMessageResponse(BaseModel):
    id: int
    room_id: int
    sender_id: Optional[int]
    content: str
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True
