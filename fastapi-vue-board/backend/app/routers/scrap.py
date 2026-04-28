from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from app.database import get_db
from app.models.scrap import Scrap
from app.schemas.scrap import ScrapCreate, ScrapResponse
# 다른 파일들과 형식을 맞춥니다.
from app.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/scraps", tags=["Scraps"])

# 1. 스크랩 추가
@router.post("/", response_model=ScrapResponse)
async def add_scrap(
    data: ScrapCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    # 중복 체크
    if data.scrap_type == "job":
        query = select(Scrap).where(Scrap.user_id == current_user.id, Scrap.job_id == data.target_id)
    else:
        query = select(Scrap).where(Scrap.user_id == current_user.id, Scrap.contest_id == data.target_id)
    
    result = await db.execute(query)
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="이미 스크랩한 항목입니다.")

    scrap = Scrap(
        user_id=current_user.id,
        job_id=data.target_id if data.scrap_type == "job" else None,
        contest_id=data.target_id if data.scrap_type == "contest" else None,
        scrap_type=data.scrap_type
    )
    db.add(scrap)
    await db.commit()
    await db.refresh(scrap)
    return scrap

# 2. 내 스크랩 목록 조회
@router.get("/", response_model=List[ScrapResponse])
async def get_my_scraps(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Scrap).where(Scrap.user_id == current_user.id))
    return result.scalars().all()

# 3. 스크랩 취소
@router.delete("/{scrap_id}")
async def delete_scrap(
    scrap_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Scrap).where(Scrap.id == scrap_id, Scrap.user_id == current_user.id))
    scrap = result.scalar_one_or_none()
    if not scrap:
        raise HTTPException(status_code=404, detail="스크랩을 찾을 수 없습니다.")
    await db.delete(scrap)
    await db.commit()
    return {"message": "스크랩이 취소되었습니다."}

# 4. 스크랩 여부 확인
@router.get("/check")
async def check_scrap(
    scrap_type: str,
    target_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    if scrap_type == "job":
        query = select(Scrap).where(Scrap.user_id == current_user.id, Scrap.job_id == target_id)
    else:
        query = select(Scrap).where(Scrap.user_id == current_user.id, Scrap.contest_id == target_id)
    
    result = await db.execute(query)
    scrap = result.scalar_one_or_none()
    return {"scrapped": scrap is not None, "scrap_id": scrap.id if scrap else None}