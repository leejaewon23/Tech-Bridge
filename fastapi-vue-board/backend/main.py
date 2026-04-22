from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.database import init_db
<<<<<<< HEAD
from app.routers import auth, post, comment, interaction, job, contest, scrap
import app.models.user        
import app.models.post
import app.models.comment
import app.models.interaction
import os
=======
from app.routers import auth, post, comment, interaction, job, contest, community, chat, report, admin, notification
import app.models.user
import app.models.post
import app.models.comment
import app.models.interaction
import app.models.community
import app.models.community_like
import app.models.chat
import app.models.job
import app.models.contest
import app.models.scrap
import app.models.report
import app.models.notification

>>>>>>> develop

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()  # 서버 시작 시 테이블 자동 생성
    yield

app = FastAPI(title="DevCareer API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 업로드된 정적 파일 서빙
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(auth.router)
app.include_router(post.router)
app.include_router(comment.router)
app.include_router(interaction.router)
app.include_router(job.router)
app.include_router(contest.router)
<<<<<<< HEAD
app.include_router(scrap.router)
=======
app.include_router(community.router)
app.include_router(chat.router)
app.include_router(report.router)
app.include_router(admin.router)
app.include_router(notification.router)
>>>>>>> develop

@app.get("/")
def health_check():
    return {"status": "ok"}
