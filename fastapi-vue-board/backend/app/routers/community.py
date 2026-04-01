from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Optional
from pydantic import BaseModel
from app.database import get_db
from app.models.post import Post  # 기존 post 모델 임포트
# 스키마가 필요하다면 기존에 정의된 것을 사용하거나 
# 간단하게 기본 모델을 반환하도록 설정합니다.

router = APIRouter(prefix="/community", tags=["Community"])

# 익명 게시글 작성을 위한 스키마
class AnonymousPostCreate(BaseModel):
    title: str
    content: str
    job_category: Optional[str] = "익명"

@router.get("/categories")
async def get_categories(db: AsyncSession = Depends(get_db)):
    # job_category 컬럼에서 중복을 제거(distinct)하고 가져옵니다.
    query = select(Post.job_category).distinct().where(Post.job_category != None)
    result = await db.execute(query)
    categories = result.scalars().all()
    return {"categories": categories}

@router.get("/posts")
async def get_posts_by_category(category: str, db: AsyncSession = Depends(get_db)):
    # 사용자가 전달한 category 문자열과 job_category가 일치하는 것만 조회
    query = select(Post).where(Post.job_category == category).order_by(Post.created_at.desc())
    result = await db.execute(query)
    posts = result.scalars().all()
    
    if not posts:
        return [] # 해당 카테고리에 글이 없으면 빈 리스트 반환
    return posts

@router.get("/popular")
async def get_popular_posts(db: AsyncSession = Depends(get_db)):
    # 조회수(views) 내림차순으로 정렬하여 상위 10개 추출
    query = select(Post).order_by(Post.views.desc()).limit(10)
    result = await db.execute(query)
    popular_posts = result.scalars().all()
    return popular_posts


@router.post("/anonymous")
async def create_anonymous_post(req: AnonymousPostCreate, db: AsyncSession = Depends(get_db)):
    # author_id를 None(NULL)으로 설정하여 누가 썼는지 알 수 없게 저장
    new_post = Post(
        title=req.title,
        content=req.content,
        job_category=req.job_category,
        author_id=None  # 익명 처리를 위해 작성자 ID를 비움
    )
    db.add(new_post)
    await db.commit()
    return {"message": "익명 게시글이 성공적으로 등록되었습니다."}

@router.get("/search")
async def search_posts(q: str, db: AsyncSession = Depends(get_db)):
    if not q or len(q) < 2:
        raise HTTPException(status_code=400, detail="검색어는 최소 2글자 이상이어야 합니다.")

    # 제목(title) 또는 내용(content)에 검색어가 포함된 게시글 조회
    # ilike를 사용하면 대소문자를 구분하지 않고 검색합니다.
    query = select(Post).where(
        (Post.title.ilike(f"%{q}%")) | 
        (Post.content.ilike(f"%{q}%"))
    ).order_by(Post.created_at.desc())

    result = await db.execute(query)
    search_results = result.scalars().all()
    
    return search_results