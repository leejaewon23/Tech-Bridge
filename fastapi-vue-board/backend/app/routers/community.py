from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func, desc
from typing import List, Optional
from app.database import get_db
from app.models.community import Community, CommunityComment, CommunityParticipant
from app.models.community_like import CommunityLike, CommunityCommentLike
from app.models.user import User
from app.schemas.community import (
    CommunityCreate, CommunityRead,
    CommunityCommentCreate, CommunityCommentRead
)
from app.dependencies import get_current_user
from app.routers.notification import create_notification

router = APIRouter(prefix="/community", tags=["Community"])


def _actor_name(user: User, is_anonymous_board: bool) -> Optional[str]:
    """익명 게시판이면 None(→ 프론트에서 '익명' 표시), 아니면 실제 username 반환"""
    return None if is_anonymous_board else user.username


# 1. 카테고리 조회
@router.get("/", response_model=List[CommunityRead])
async def get_communities(category: Optional[str] = None, db: AsyncSession = Depends(get_db)):
    query = select(Community)
    if category:
        query = query.where(Community.category == category)
    result = await db.execute(query)
    return result.scalars().all()


# 2. 인기 게시판 (댓글 수 기준)
@router.get("/popular", response_model=List[CommunityRead])
async def get_popular_communities(limit: int = 10, db: AsyncSession = Depends(get_db)):
    query = (
        select(Community)
        .join(CommunityComment, CommunityComment.community_id == Community.id, isouter=True)
        .group_by(Community.id)
        .order_by(desc(func.count(CommunityComment.id)))
        .limit(limit)
    )
    result = await db.execute(query)
    return result.scalars().all()


# 3. 직무별 게시판 조회
@router.get("/job/{job_category}", response_model=List[CommunityRead])
async def get_communities_by_job(job_category: str, db: AsyncSession = Depends(get_db)):
    query = (
        select(Community)
        .where(Community.category == job_category)
        .order_by(Community.created_at.desc())
    )
    result = await db.execute(query)
    return result.scalars().all()


# 4. 익명 게시글 작성 (인증 불필요)
@router.post("/anonymous", response_model=CommunityRead)
async def create_anonymous_community(req: CommunityCreate, db: AsyncSession = Depends(get_db)):
    new_community = Community(
        title=req.title,
        content=req.content,
        category=req.category,
        is_anonymous=True,
        owner_id=None
    )
    db.add(new_community)
    await db.commit()
    await db.refresh(new_community)
    return new_community


# 5. 커뮤니티 게시글 좋아요 토글 (인증 필요)
@router.post("/{community_id}/like")
async def toggle_community_like(
    community_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    community = await db.get(Community, community_id)
    if not community:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")

    query = select(CommunityLike).where(
        CommunityLike.community_id == community_id,
        CommunityLike.user_id == current_user.id,
    )
    result = await db.execute(query)
    existing = result.scalars().first()

    if existing:
        await db.delete(existing)
        await db.commit()
        return {"message": "좋아요가 취소되었습니다.", "is_liked": False}

    db.add(CommunityLike(community_id=community_id, user_id=current_user.id))
    await db.commit()

    # 알림: 게시글 작성자에게 (자신의 글 제외, 익명 게시판은 owner_id=None)
    if community.owner_id and community.owner_id != current_user.id:
        actor = _actor_name(current_user, community.is_anonymous)
        display = actor if actor else "익명"
        await create_notification(
            db=db,
            recipient_id=community.owner_id,
            actor_name=actor,
            notification_type="community_like",
            message=f"{display}님이 좋아요를 눌렀습니다.",
            related_type="community",
            related_id=community_id,
        )

    return {"message": "좋아요를 눌렀습니다.", "is_liked": True}


# 6. 댓글 + 대댓글 작성 (인증 필요)
@router.post("/{community_id}/comments", response_model=CommunityCommentRead)
async def create_comment(
    community_id: int,
    req: CommunityCommentCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    community = await db.get(Community, community_id)
    if not community:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")

    if req.parent_id:
        parent = await db.get(CommunityComment, req.parent_id)
        if not parent:
            raise HTTPException(status_code=404, detail="부모 댓글을 찾을 수 없습니다.")

    new_comment = CommunityComment(
        community_id=community_id,
        user_id=None if req.is_anonymous else current_user.id,
        content=req.content,
        is_anonymous=req.is_anonymous,
        parent_id=req.parent_id,
    )
    db.add(new_comment)
    await db.commit()
    await db.refresh(new_comment)

    # 알림: 게시글 작성자에게 (익명 게시판이면 익명 처리)
    if community.owner_id and community.owner_id != current_user.id:
        actor = _actor_name(current_user, community.is_anonymous)
        display = actor if actor else "익명"
        await create_notification(
            db=db,
            recipient_id=community.owner_id,
            actor_name=actor,
            notification_type="community_comment",
            message=f"{display}님이 댓글을 작성하였습니다.",
            related_type="community",
            related_id=community_id,
        )

    # 대댓글인 경우: 부모 댓글 작성자에게도 알림 (부모 작성자 != 게시글 작성자일 때)
    if req.parent_id and parent.user_id and parent.user_id != current_user.id:
        if not community.owner_id or parent.user_id != community.owner_id:
            actor = _actor_name(current_user, community.is_anonymous)
            display = actor if actor else "익명"
            await create_notification(
                db=db,
                recipient_id=parent.user_id,
                actor_name=actor,
                notification_type="community_comment",
                message=f"{display}님이 대댓글을 작성하였습니다.",
                related_type="community",
                related_id=community_id,
            )

    return new_comment


# 7. 댓글 목록 조회
@router.get("/{community_id}/comments", response_model=List[CommunityCommentRead])
async def get_comments(community_id: int, db: AsyncSession = Depends(get_db)):
    query = (
        select(CommunityComment)
        .where(
            CommunityComment.community_id == community_id,
            CommunityComment.parent_id == None,
        )
        .order_by(CommunityComment.created_at.asc())
    )
    result = await db.execute(query)
    return result.scalars().all()


# 8. 댓글 좋아요 토글 (인증 필요)
@router.post("/comments/{comment_id}/like")
async def toggle_comment_like(
    comment_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    comment = await db.get(CommunityComment, comment_id)
    if not comment:
        raise HTTPException(status_code=404, detail="댓글을 찾을 수 없습니다.")

    query = select(CommunityCommentLike).where(
        CommunityCommentLike.comment_id == comment_id,
        CommunityCommentLike.user_id == current_user.id,
    )
    result = await db.execute(query)
    existing = result.scalars().first()

    if existing:
        await db.delete(existing)
        await db.commit()
        return {"message": "댓글 좋아요가 취소되었습니다.", "is_liked": False}

    db.add(CommunityCommentLike(comment_id=comment_id, user_id=current_user.id))
    await db.commit()

    # 알림: 댓글 작성자에게 (익명 댓글이면 user_id=None이므로 알림 생략)
    if comment.user_id and comment.user_id != current_user.id:
        # 해당 커뮤니티 게시글이 익명 게시판인지 확인
        community = await db.get(Community, comment.community_id)
        is_anon_board = community.is_anonymous if community else False
        actor = _actor_name(current_user, is_anon_board)
        display = actor if actor else "익명"
        await create_notification(
            db=db,
            recipient_id=comment.user_id,
            actor_name=actor,
            notification_type="community_like",
            message=f"{display}님이 댓글에 좋아요를 눌렀습니다.",
            related_type="community",
            related_id=comment.community_id,
        )

    return {"message": "댓글 좋아요를 눌렀습니다.", "is_liked": True}
