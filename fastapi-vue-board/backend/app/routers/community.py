from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func, desc
from typing import List, Optional
from app.database import get_db
from app.models.community import Community, CommunityComment, CommunityParticipant
from app.models.community_like import CommunityLike, CommunityCommentLike
from app.schemas.community import (
    CommunityCreate, CommunityRead,
    CommunityCommentCreate, CommunityCommentRead
)

router = APIRouter(prefix="/community", tags=["Community"])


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


# 4. 익명 게시글 작성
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


# 5. 커뮤니티 게시글 좋아요 토글
@router.post("/{community_id}/like")
async def toggle_community_like(community_id: int, user_id: int, db: AsyncSession = Depends(get_db)):
    query = select(CommunityLike).where(
        CommunityLike.community_id == community_id,
        CommunityLike.user_id == user_id
    )
    result = await db.execute(query)
    existing = result.scalars().first()

    if existing:
        await db.delete(existing)
        await db.commit()
        return {"message": "좋아요가 취소되었습니다.", "is_liked": False}
    else:
        db.add(CommunityLike(community_id=community_id, user_id=user_id))
        await db.commit()
        return {"message": "좋아요를 눌렀습니다.", "is_liked": True}


# 6. 댓글 + 대댓글 작성 (parent_id 없으면 댓글, 있으면 대댓글)
@router.post("/{community_id}/comments", response_model=CommunityCommentRead)
async def create_comment(
    community_id: int,
    req: CommunityCommentCreate,
    user_id: int = 1,
    db: AsyncSession = Depends(get_db)
):
    # 게시글 존재 확인
    community = await db.get(Community, community_id)
    if not community:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")

    # 대댓글인 경우 부모 댓글 존재 확인
    if req.parent_id:
        parent = await db.get(CommunityComment, req.parent_id)
        if not parent:
            raise HTTPException(status_code=404, detail="부모 댓글을 찾을 수 없습니다.")

    new_comment = CommunityComment(
        community_id=community_id,
        user_id=None if req.is_anonymous else user_id,
        content=req.content,
        is_anonymous=req.is_anonymous,
        parent_id=req.parent_id
    )
    db.add(new_comment)
    await db.commit()
    await db.refresh(new_comment)
    return new_comment


# 7. 댓글 목록 조회
@router.get("/{community_id}/comments", response_model=List[CommunityCommentRead])
async def get_comments(community_id: int, db: AsyncSession = Depends(get_db)):
    query = (
        select(CommunityComment)
        .where(
            CommunityComment.community_id == community_id,
            CommunityComment.parent_id == None  # 최상위 댓글만
        )
        .order_by(CommunityComment.created_at.asc())
    )
    result = await db.execute(query)
    return result.scalars().all()


# 8. 댓글 좋아요 토글
@router.post("/comments/{comment_id}/like")
async def toggle_comment_like(comment_id: int, user_id: int, db: AsyncSession = Depends(get_db)):
    query = select(CommunityCommentLike).where(
        CommunityCommentLike.comment_id == comment_id,
        CommunityCommentLike.user_id == user_id
    )
    result = await db.execute(query)
    existing = result.scalars().first()

    if existing:
        await db.delete(existing)
        await db.commit()
        return {"message": "댓글 좋아요가 취소되었습니다.", "is_liked": False}
    else:
        db.add(CommunityCommentLike(comment_id=comment_id, user_id=user_id))
        await db.commit()
        return {"message": "댓글 좋아요를 눌렀습니다.", "is_liked": True}