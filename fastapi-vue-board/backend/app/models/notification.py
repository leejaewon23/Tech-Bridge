from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.database import Base


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    recipient_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    actor_name = Column(String(100), nullable=True)  # 익명 게시판이면 None → 프론트에서 "익명" 표시
    notification_type = Column(String(50), nullable=False)
    # 타입 목록: community_like | community_comment | post_like | post_comment | chat
    message = Column(Text, nullable=False)
    related_type = Column(String(50), nullable=True)   # community | post | chat_room
    related_id = Column(Integer, nullable=True)
    is_read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
