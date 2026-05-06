from fastapi import APIRouter, Depends, HTTPException, WebSocket, WebSocketDisconnect
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func, desc
from sqlalchemy.orm import selectinload
from typing import List
from jose import JWTError

from app.database import get_db, AsyncSessionLocal
from app.models.user import User
from app.models.chat import ChatRoom, ChatMember, ChatMessage
from app.schemas.chat import (
    ChatRoomCreate, ChatRoomResponse,
    ChatMemberResponse, ChatMessageResponse
)
from app.core.security import decode_token

router = APIRouter(prefix="/chat", tags=["Chat"])


# ── 현재 유저 가져오기
async def get_current_user(token: str, db: AsyncSession = Depends(get_db)):
    try:
        payload = decode_token(token)
        user_id = int(payload.get("sub"))
    except (JWTError, TypeError, ValueError):
        raise HTTPException(status_code=401, detail="토큰이 유효하지 않습니다")
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="유저를 찾을 수 없습니다")
    return user


# ── WebSocket 연결 관리
class ConnectionManager:
    def __init__(self):
        self.active: dict[int, list[WebSocket]] = {}

    def add(self, room_id: int, ws: WebSocket):
        self.active.setdefault(room_id, []).append(ws)

    def disconnect(self, room_id: int, ws: WebSocket):
        if room_id in self.active:
            self.active[room_id].remove(ws)

    async def broadcast(self, room_id: int, message: str):
        for ws in self.active.get(room_id, []):
            try:
                await ws.send_text(message)
            except:
                pass


manager = ConnectionManager()


# ── 1. 채팅방 생성 또는 조회
@router.post("/rooms", response_model=ChatRoomResponse, status_code=201)
async def create_room(
    data: ChatRoomCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # 1:1 채팅인 경우 기존 방이 있는지 먼저 확인
    if data.type == "direct" and len(data.member_ids) == 1:
        other_id = data.member_ids[0]
        # 내가 나 자신에게 보내는 것은 방지 (필요 시 허용 가능)
        if other_id == current_user.id:
            raise HTTPException(status_code=400, detail="자기 자신과는 대화할 수 없습니다")
            
        stmt = (
            select(ChatRoom)
            .join(ChatMember)
            .where(ChatRoom.type == "direct")
            .where(ChatMember.user_id.in_([current_user.id, other_id]))
            .group_by(ChatRoom.id)
            .having(func.count(ChatMember.id) == 2)
        )
        existing = await db.execute(stmt)
        room = existing.scalar_one_or_none()
        if room:
            # 기존 방이 있으면 정보 보강해서 반환
            return await _get_room_with_details(room.id, current_user.id, db)

    # 방 새로 생성
    room = ChatRoom(name=data.name, type=data.type, created_by=current_user.id)
    db.add(room)
    await db.flush()

    # 나 추가
    db.add(ChatMember(room_id=room.id, user_id=current_user.id))
    # 상대방들 추가
    for uid in data.member_ids:
        if uid == current_user.id: continue
        user_check = await db.execute(select(User).where(User.id == uid))
        if not user_check.scalar_one_or_none():
            raise HTTPException(status_code=404, detail=f"유저 {uid}를 찾을 수 없습니다")
        db.add(ChatMember(room_id=room.id, user_id=uid))

    await db.commit()
    return await _get_room_with_details(room.id, current_user.id, db)


# ── 2. 내 채팅방 목록 (상세 정보 포함)
@router.get("/rooms", response_model=List[ChatRoomResponse])
async def get_rooms(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # 내가 속한 모든 방 ID 조회
    stmt = select(ChatRoom.id).join(ChatMember).where(ChatMember.user_id == current_user.id)
    result = await db.execute(stmt)
    room_ids = result.scalars().all()
    
    rooms_data = []
    for rid in room_ids:
        rd = await _get_room_with_details(rid, current_user.id, db)
        rooms_data.append(rd)
        
    # 최근 메시지 시간 순 정렬
    rooms_data.sort(key=lambda x: x.last_message_time or x.created_at, reverse=True)
    return rooms_data


# ── 3. 채팅방 상세 조회
@router.get("/rooms/{room_id}", response_model=ChatRoomResponse)
async def get_room(
    room_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await _check_member(room_id, current_user.id, db)
    return await _get_room_with_details(room_id, current_user.id, db)


# ── 상세 정보 조회 헬퍼
async def _get_room_with_details(room_id: int, user_id: int, db: AsyncSession):
    stmt = (
        select(ChatRoom)
        .options(selectinload(ChatRoom.members).selectinload(ChatMember.user))
        .where(ChatRoom.id == room_id)
    )
    res = await db.execute(stmt)
    room = res.scalar_one()
    
    # 마지막 메시지 조회
    msg_stmt = (
        select(ChatMessage)
        .where(ChatMessage.room_id == room_id)
        .order_by(desc(ChatMessage.created_at))
        .limit(1)
    )
    msg_res = await db.execute(msg_stmt)
    last_msg = msg_res.scalar_one_or_none()
    
    # 안 읽은 메시지 수
    unread_stmt = (
        select(func.count(ChatMessage.id))
        .where(and_(
            ChatMessage.room_id == room_id,
            ChatMessage.sender_id != user_id,
            ChatMessage.is_read == False
        ))
    )
    unread_res = await db.execute(unread_stmt)
    unread_count = unread_res.scalar()
    
    # 응답 객체 구성
    room_resp = ChatRoomResponse.from_orm(room)
    if last_msg:
        room_resp.last_message = last_msg.content
        room_resp.last_message_time = last_msg.created_at
    room_resp.unread_count = unread_count
    
    return room_resp


# ── 4. 채팅방 나가기
@router.delete("/rooms/{room_id}")
async def leave_room(
    room_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    member = await _get_member(room_id, current_user.id, db)
    await db.delete(member)
    await db.commit()
    return {"message": "채팅방에서 나갔습니다"}


# ── 5. 참여자 목록
@router.get("/rooms/{room_id}/members", response_model=List[ChatMemberResponse])
async def get_members(
    room_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await _check_member(room_id, current_user.id, db)
    result = await db.execute(
        select(ChatMember).where(ChatMember.room_id == room_id)
    )
    return result.scalars().all()


# ── 6. 메시지 조회
@router.get("/rooms/{room_id}/messages", response_model=List[ChatMessageResponse])
async def get_messages(
    room_id: int,
    skip: int = 0,
    limit: int = 50,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await _check_member(room_id, current_user.id, db)
    result = await db.execute(
        select(ChatMessage)
        .where(ChatMessage.room_id == room_id)
        .order_by(ChatMessage.created_at.asc())
        .offset(skip).limit(limit)
    )
    return result.scalars().all()


# ── 7. 읽음 처리
@router.patch("/rooms/{room_id}/read")
async def mark_as_read(
    room_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await _check_member(room_id, current_user.id, db)
    result = await db.execute(
        select(ChatMessage).where(
            and_(
                ChatMessage.room_id == room_id,
                ChatMessage.sender_id != current_user.id,
                ChatMessage.is_read == False,
            )
        )
    )
    messages = result.scalars().all()
    for msg in messages:
        msg.is_read = True
    await db.commit()
    return {"message": f"{len(messages)}개의 메시지를 읽음 처리했습니다"}


# ── 8. WebSocket 실시간 메시지 전송
@router.websocket("/ws/{room_id}")
async def websocket_endpoint(
    room_id: int,
    websocket: WebSocket,
    token: str,
):
    await websocket.accept()

    try:
        payload = decode_token(token)
        user_id = int(payload.get("sub"))
    except (JWTError, TypeError, ValueError):
        await websocket.close(code=1008)
        return

    async with AsyncSessionLocal() as db:
        member_check = await db.execute(
            select(ChatMember).where(
                and_(ChatMember.room_id == room_id, ChatMember.user_id == user_id)
            )
        )
        if not member_check.scalar_one_or_none():
            await websocket.close(code=1008)
            return

        # 발신자 username 조회 (알림 메시지용)
        sender_result = await db.execute(select(User).where(User.id == user_id))
        sender = sender_result.scalar_one_or_none()
        sender_username = sender.username if sender else str(user_id)

    manager.add(room_id, websocket)
    try:
        while True:
            text = await websocket.receive_text()

            async with AsyncSessionLocal() as db:
                msg = ChatMessage(room_id=room_id, sender_id=user_id, content=text)
                db.add(msg)
                await db.commit()

                # 같은 방 멤버들에게 알림 전송 (발신자 제외)
                members_result = await db.execute(
                    select(ChatMember).where(ChatMember.room_id == room_id)
                )
                room_members = members_result.scalars().all()

            # 알림은 DB 세션 종료 후 별도 처리
            await _send_chat_notifications(
                room_id=room_id,
                sender_id=user_id,
                sender_username=sender_username,
                members=room_members,
            )

            await manager.broadcast(room_id, f"{user_id}: {text}")
    except WebSocketDisconnect:
        manager.disconnect(room_id, websocket)


async def _send_chat_notifications(
    room_id: int,
    sender_id: int,
    sender_username: str,
    members: list,
):
    """채팅 메시지 수신 알림 - 발신자 제외 모든 멤버에게 전송"""
    # notification_manager를 지연 import하여 순환 참조 방지
    from app.routers.notification import notification_manager, create_notification

    for member in members:
        if member.user_id == sender_id:
            continue
        async with AsyncSessionLocal() as db:
            await create_notification(
                db=db,
                recipient_id=member.user_id,
                actor_name=sender_username,
                notification_type="chat",
                message=f"{sender_username}님에게 연락이 왔습니다.",
                related_type="chat_room",
                related_id=room_id,
            )


# ── 내부 헬퍼
async def _get_member(room_id: int, user_id: int, db: AsyncSession) -> ChatMember:
    result = await db.execute(
        select(ChatMember).where(
            and_(ChatMember.room_id == room_id, ChatMember.user_id == user_id)
        )
    )
    member = result.scalar_one_or_none()
    if not member:
        raise HTTPException(status_code=403, detail="해당 채팅방의 멤버가 아닙니다")
    return member


async def _check_member(room_id: int, user_id: int, db: AsyncSession):
    await _get_member(room_id, user_id, db)