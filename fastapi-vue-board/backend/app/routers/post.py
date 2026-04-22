from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select , desc , func
from typing import List, Optional

from app.database import get_db
from app.models.post import Post
from app.schemas.post import PostCreate, PostUpdate, PostResponse
from app.models.user import User
from app.models.interaction import PostLike

router = APIRouter(prefix="/posts", tags=["posts"])

# 1. 목록 조회 + 검색 + 필터링 (GET)
@router.get("/", response_model=List[PostResponse])
async def get_posts(
    skip: int = 0,
    limit: int = 10,
    search: Optional[str] = Query(None, description="제목 또는 내용 검색"),
    job_category: Optional[str] = Query(None, description="직무별 필터"),
    region: Optional[str] = Query(None, description="지역별 필터"),
    db: AsyncSession = Depends(get_db)
):
    query = (
        select(Post, User.username, func.count(PostLike.post_id).label("like_count"))
        .join(User, Post.author_id == User.id, isouter=True)
        .outerjoin(PostLike, Post.id == PostLike.post_id)
        .group_by(Post.id, User.username)
    )

    if search:
        query = query.where(Post.title.ilike(f"%{search}%") | Post.content.ilike(f"%{search}%"))
    if job_category:
        query = query.where(Post.job_category == job_category)
    if region:
        query = query.where(Post.region == region)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    posts = []
    for post, username, like_count in result.all():
        post_dict = {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "job_category": post.job_category,
            "region": post.region,
            "author_id": post.author_id,
            "author_name": username,
            "view_count": post.view_count,
            "like_count": like_count,  # ← 추가
            "created_at": post.created_at,
            "updated_at": post.updated_at,
        }
        posts.append(post_dict)
    return posts

@router.get("/popular", response_model=list[PostResponse])
async def get_popular_posts(db: AsyncSession = Depends(get_db)):
    # 조회수(view_count)를 기준으로 내림차순(desc) 정렬하여 10개만 가져옵니다.
    query = select(Post).order_by(desc(Post.view_count)).limit(10)
    result = await db.execute(query)
    popular_posts = result.scalars().all()
    
    return popular_posts



# 2. 상세 조회 (GET)
@router.get("/{post_id}", response_model=PostResponse)
async def get_post(post_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Post, User.username)
        .join(User, Post.author_id == User.id, isouter=True)
        .where(Post.id == post_id)
    )
    row = result.first()
    if not row:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")
    
    post, username = row
    post.author_name = username
    post.view_count += 1
    await db.commit()
    await db.refresh(post)
    return post

# 3. 게시글 작성 (POST)
@router.post("/", response_model=PostResponse)
async def create_post(data: PostCreate, db: AsyncSession = Depends(get_db)):
    post = Post(**data.model_dump())
    db.add(post)
    await db.commit()
    await db.refresh(post)
    return post

# 4. 게시글 수정 (PATCH)
@router.patch("/{post_id}", response_model=PostResponse)
async def update_post(post_id: int, data: PostUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar()
    if not post:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")

    # 입력된 데이터만 업데이트
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(post, key, value)

    await db.commit()
    await db.refresh(post)
    return post

# 5. 게시글 삭제 (DELETE)
@router.delete("/{post_id}")
async def delete_post(post_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar()
    if not post:
        raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")

    await db.delete(post)
    await db.commit()
    return {"message": "게시글이 성공적으로 삭제되었습니다."}