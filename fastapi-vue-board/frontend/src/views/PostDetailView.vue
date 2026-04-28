<template>
  <div class="post-detail-container">

    <header class="post-header reveal" style="--index: 0">
      <p class="subtitle" v-if="post.job_category">{{ post.job_category }} / {{ post.region }}</p>
      <p class="subtitle" v-else>COMMUNITY BOARD</p>
      <h1 class="title">{{ post.title }}</h1>
      <div class="post-meta">
        <span>작성자: {{ post.author_id }}</span>
        <span class="divider">|</span>
        <span>작성일: {{ formatDate(post.created_at) }}</span>
        <span class="divider">|</span>
        <span>조회수: {{ post.view_count || 0 }}</span>
      </div>
    </header>

    <div class="content-card card reveal" style="--index: 1">
      <div class="post-content" style="white-space: pre-wrap;">
        {{ post.content }}
      </div>
    </div>

    <div class="interaction-section reveal" style="--index: 2">

      <div class="like-wrapper">
        <button class="like-btn" :class="{ 'liked': isLiked }" @click="toggleLike">
          <i class="fas fa-heart" v-if="isLiked"></i>
          <i class="far fa-heart" v-else></i>
          <span>좋아요 {{ likeCount }}</span>
        </button>
      </div>

      <hr class="section-divider" />

      <div class="comments-section">
        <h3 class="comments-title">댓글 <span>{{ comments.length }}</span></h3>

        <div class="comment-input-box">
          <textarea v-model="newComment" placeholder="댓글을 남겨보세요." rows="3"></textarea>
          <div class="comment-actions">
            <button class="submit-comment-btn" @click="submitComment" :disabled="!newComment.trim()">
              등록
            </button>
          </div>
        </div>

        <div class="comment-list">
          <div v-for="comment in comments" :key="comment.id" class="comment-item">
            <div class="comment-avatar">
              <div class="avatar-placeholder">{{ comment.author_id ? String(comment.author_id).charAt(0) : 'U' }}</div>
            </div>
            <div class="comment-content">
              <div class="comment-header">
                <span class="comment-author">User_{{ comment.author_id }}</span>
                <span class="comment-date">{{ formatDate(comment.created_at) }}</span>
              </div>
              <p class="comment-text">{{ comment.content }}</p>
            </div>
          </div>

          <div v-if="comments.length === 0" class="no-comments">
            첫 번째 댓글을 남겨보세요!
          </div>
        </div>
      </div>
    </div>

    <div class="action-buttons reveal" style="--index: 3">
      <button class="back-btn" @click="goBack">목록으로</button>
    </div>

  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      post: {},

      // 새로 추가된 데이터 상태
      comments: [],      // 댓글 목록 배열
      newComment: '',    // 새로 작성할 댓글 내용
      likeCount: 0,      // 좋아요 개수
      isLiked: false,    // 현재 사용자의 좋아요 여부
      currentUserId: null,
    };
  },
  async created() {
    await this.fetchPostDetail();
    // 실제 서버가 준비되면 아래 주석을 풀고 사용하세요.
    await this.fetchCurrentUser();  // ← 이게 있어야 해요

    // await this.fetchComments();
    await this.fetchLikeStatus();
  },
  methods: {
    async fetchPostDetail() {
      const postId = this.$route.params.id;
      try {
        const response = await axios.get(`http://localhost:8000/posts/${postId}`);
        this.post = response.data;
      } catch (error) {
        console.error("게시글 로드 오류:", error);
      }
    },

    // 날짜 포맷
    formatDate(dateString) {
      if (!dateString) return '';
      const date = new Date(dateString);
      return `${date.getFullYear()}.${String(date.getMonth() + 1).padStart(2, '0')}.${String(date.getDate()).padStart(2, '0')} ${String(date.getHours()).padStart(2, '0')}:${String(date.getMinutes()).padStart(2, '0')}`;
    },
    goBack() {
      this.$router.push('/posts');
    },

    // ========== 새로 추가된 메서드들 ==========

    // 서버에서 댓글 목록 가져오기 (API 연동 시 사용)
    async fetchComments() {
      try {
        const response = await axios.get(`http://localhost:8000/posts/${this.$route.params.id}/comments`);
        this.comments = response.data;
      } catch (error) {
        console.error("댓글 불러오기 실패:", error);
      }
    },

    // 좋아요 토글 (프론트엔드 단독 시뮬레이션 포함)
    async toggleLike() {
      console.log("currentUserId:", this.currentUserId);  // ← 추가
      const token = localStorage.getItem('access_token');
      if (!token) {
        alert("로그인 후 이용할 수 있습니다.");
        return;
      }

      // 현재 유저 id 가져오기 (data에 userId가 있어야 해요)
      const userId = this.currentUserId;

      this.isLiked = !this.isLiked;
      this.likeCount += this.isLiked ? 1 : -1;

      try {
        if (this.isLiked) {
          // 좋아요 추가
          await axios.post(
            `http://localhost:8000/interactions/${this.$route.params.id}/likes`,
            { user_id: userId }
          );
        } else {
          // 좋아요 취소
          await axios.delete(
            `http://localhost:8000/interactions/${this.$route.params.id}/likes/${userId}`
          );
        }
      } catch (error) {
        console.error("좋아요 처리 실패:", error);
        this.isLiked = !this.isLiked;
        this.likeCount += this.isLiked ? 1 : -1;
      }
    },

    // 현재 로그인 유저 정보 가져오기
    async fetchCurrentUser() {
      const token = localStorage.getItem('access_token');
      if (!token) return;
      try {
        const res = await axios.get('http://localhost:8000/auth/me', {
          headers: { Authorization: `Bearer ${token}` }
        });
        this.currentUserId = res.data.id;
      } catch (e) {
        console.error("유저 정보 로드 실패:", e);
      }
    },

    // 현재 유저의 좋아요 여부 + 좋아요 수 가져오기
    async fetchLikeStatus() {
      const postId = this.$route.params.id;
      try {
        // 좋아요 수는 post 데이터에서 가져오기
        this.likeCount = this.post.like_count || 0;

        // 현재 유저가 좋아요 눌렀는지 확인
        if (!this.currentUserId) return;
        const res = await axios.get(
          `http://localhost:8000/interactions/${postId}/likes/${this.currentUserId}`
        );
        this.isLiked = res.data.liked;
      } catch (e) {
        this.isLiked = false;
      }
    },

    // 댓글 등록
    async submitComment() {
      if (!this.newComment.trim()) return;

      const payload = {
        content: this.newComment,
        author_id: 1 // 테스트용 고정 ID
      };

      try {
        // API 연동 전 화면 테스트용 코드
        this.comments.push({
          id: Date.now(),
          content: this.newComment,
          author_id: 1,
          created_at: new Date().toISOString()
        });
        this.newComment = ''; // 입력창 초기화

        // TODO: API가 준비되면 아래 코드로 대체하세요.
        /*
        const response = await axios.post(`http://localhost:8000/posts/${this.$route.params.id}/comments`, payload);
        this.comments.push(response.data);
        this.newComment = '';
        */
      } catch (error) {
        console.error("댓글 등록 실패:", error);
        alert("댓글 등록에 실패했습니다.");
      }
    }
  }
};
</script>

<style scoped>
/* 기존 스타일 유지 */
.post-detail-container {
  max-width: 900px;
  margin: 0 auto;
  padding: 60px 20px;
}

.post-header {
  text-align: left;
  margin-bottom: 40px;
  border-bottom: 2px solid #f0ede9;
  padding-bottom: 30px;
}

.subtitle {
  color: #a68b6a;
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 2px;
  margin-bottom: 12px;
}

.title {
  font-size: 38px;
  font-weight: 800;
  color: #1a1a1a;
  margin-bottom: 20px;
  line-height: 1.3;
}

.post-meta {
  display: flex;
  gap: 15px;
  font-size: 15px;
  color: #888;
  font-weight: 500;
}

.divider {
  color: #ddd;
}

.content-card {
  background: white;
  padding: 50px 40px;
  border-radius: 24px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.03);
  min-height: 300px;
  margin-bottom: 40px;
}

.post-content {
  font-size: 17px;
  color: #333;
  line-height: 1.8;
}

.action-buttons {
  display: flex;
  justify-content: center;
  margin-top: 40px;
}

.back-btn {
  padding: 14px 40px;
  background: #f8f6f3;
  color: #5d4037;
  border: 1px solid #e0d8d0;
  border-radius: 14px;
  font-size: 16px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s;
}

.back-btn:hover {
  background: #5d4037;
  color: white;
}

/* ========================================= */
/* 새로 추가된 상호작용(좋아요/댓글) 스타일 */
/* ========================================= */

.interaction-section {
  background: transparent;
  margin-bottom: 40px;
}

/* 좋아요 버튼 */
.like-wrapper {
  display: flex;
  justify-content: center;
  margin-bottom: 30px;
}

.like-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 24px;
  background: white;
  border: 1px solid #e0d8d0;
  border-radius: 30px;
  font-size: 16px;
  font-weight: 600;
  color: #555;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
}

.like-btn i {
  font-size: 18px;
  color: #ccc;
}

.like-btn.liked i {
  color: #ff4757;
}

.like-btn.liked {
  border-color: #ff4757;
  color: #ff4757;
}

.like-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.1);
}

.section-divider {
  border: 0;
  height: 1px;
  background: #eaeaea;
  margin-bottom: 30px;
}

/* 댓글 영역 */
.comments-title {
  font-size: 18px;
  font-weight: 700;
  color: #333;
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.comments-title span {
  color: #a68b6a;
}

/* 댓글 입력창 */
.comment-input-box {
  background: white;
  border: 1px solid #e0d8d0;
  border-radius: 16px;
  padding: 15px;
  margin-bottom: 30px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.02);
}

.comment-input-box textarea {
  width: 100%;
  border: none;
  resize: none;
  outline: none;
  font-size: 15px;
  color: #333;
  font-family: inherit;
}

.comment-actions {
  display: flex;
  justify-content: flex-end;
  margin-top: 10px;
}

.submit-comment-btn {
  background: #5d4037;
  color: white;
  border: none;
  padding: 8px 20px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.submit-comment-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.submit-comment-btn:hover:not(:disabled) {
  background: #4a332c;
}

/* 댓글 목록 */
.comment-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.comment-item {
  display: flex;
  gap: 15px;
  padding-bottom: 20px;
  border-bottom: 1px solid #f5f5f5;
}

.comment-avatar .avatar-placeholder {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: #f0ede9;
  color: #a68b6a;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 18px;
}

.comment-content {
  flex: 1;
}

.comment-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 6px;
}

.comment-author {
  font-size: 15px;
  font-weight: 700;
  color: #333;
}

.comment-date {
  font-size: 13px;
  color: #999;
}

.comment-text {
  font-size: 15px;
  color: #555;
  line-height: 1.5;
  white-space: pre-wrap;
}

.no-comments {
  text-align: center;
  padding: 40px 0;
  color: #888;
  font-size: 15px;
  background: #fdfdfd;
  border-radius: 12px;
  border: 1px dashed #ddd;
}
</style>