  <template>
    <div class="community-page-wrapper min-h-screen">
      <header class="contest-header reveal">
        <p class="subtitle">COMMUNITY</p>
        <h1 class="title">💬 커뮤니티</h1>
        <h3>개발자들과 소통하고 지식을 나누세요</h3>
      </header>

      <main class="page-main">
        <!-- 검색/필터 + 글쓰기 -->
        <div class="filter-wrapper reveal mb-10">
          <div class="search-box">
            <input v-model="searchQuery" type="text" placeholder="키워드, 게시판, 태그 검색" class="search-input">
          </div>
          <div class="filter-right">
            <div class="sort-options">
              <span :class="{ active: currentFilter === '인기순' }" @click="currentFilter = '인기순'">인기순</span>
              <span class="divider">|</span>
              <span :class="{ active: currentFilter === '최신순' }" @click="currentFilter = '최신순'">최신순</span>
              <span class="divider">|</span>
              <span :class="{ active: currentFilter === '조회순' }" @click="currentFilter = '조회순'">조회순</span>
            </div>
            <button class="write-btn" @click="openWriteModal">
              <i class="fas fa-pen"></i> 글쓰기
            </button>
          </div>
        </div>

        <!-- 2단 레이아웃 -->
        <div class="content-layout">
          <!-- 좌측 메인 -->
          <div class="main-column">
            <section class="mb-16 reveal">
              <h2 class="section-title">📋 게시판 카테고리</h2>
              <div class="category-grid">
                <div v-for="cat in categoryCards" :key="cat.id" class="category-card-fixed"
                  :class="{ active: selectedBoard === cat.id }" @click="selectedBoard = cat.id">
                  <div :style="{ backgroundColor: cat.color + '15' }" class="icon-box">
                    <span class="text-xl">{{ cat.icon }}</span>
                  </div>
                  <div class="cat-info">
                    <h3 class="cat-name">{{ cat.name }}</h3>
                    <span class="cat-count">{{ cat.postCount }}개</span>
                  </div>
                </div>
              </div>
            </section>

            <section class="reveal">
              <h2 class="section-title">🔥 이번 주 인기 게시글</h2>
              <div class="post-grid">
                <div v-for="post in filteredPosts" :key="post.id" class="post-card card">
                  <div class="card-body">
                    <div class="card-top-info">
                      <div class="author-profile">
                        <div class="author-avatar">{{ post.author[0] }}</div>
                        <div class="author-details">
                          <span class="name">{{ post.author }}</span>
                          <span class="category-tag">{{ post.category }}</span>
                        </div>
                      </div>
                      <div class="time-badge">{{ post.time }}</div>
                    </div>
                    <h3 class="post-title">{{ post.title }}</h3>
                    <p class="post-summary">{{ post.content }}</p>
                    <div class="card-footer">
                      <div class="footer-item">
                        <span class="label">조회수</span>
                        <span class="value">{{ post.view_count.toLocaleString() }}</span>
                      </div>
                      <div class="footer-item">
                        <span class="label">댓글</span>
                        <span class="value">{{ post.comments }}</span>
                      </div>
                    </div>
                  </div>
                  <div class="card-action">
                    <button class="apply-btn">게시글 상세보기</button>
                  </div>
                </div>
              </div>
            </section>

            <section class="reveal">
              <h2 class="section-title">🕒 최근 게시글</h2>
              <div class="grid grid-cols-1 gap-8">
                <div v-for="post in recentPosts" :key="post.id" class="post-card card">
                  <div class="card-body">
                    <div class="card-top-info">
                      <div class="author-profile">
                        <div class="author-avatar secondary">{{ post.author[0] }}</div>
                        <div class="author-details">
                          <span class="name">{{ post.author }}</span>
                          <span class="category-tag">{{ post.category }}</span>
                        </div>
                      </div>
                      <div class="time-badge-recent">{{ post.time }}</div>
                    </div>
                    <h3 class="post-title">{{ post.title }}</h3>
                    <p class="post-summary">{{ post.content }}</p>
                  </div>
                  <div class="card-action">
                    <div class="card-footer">
                      <div class="footer-item">
                        <span class="label">조회수</span>
                        <span class="value">{{ post.view_count.toLocaleString() }}</span>
                      </div>
                      <div class="footer-item">
                        <span class="label">댓글</span>
                        <span class="value">{{ post.comments }}</span>
                      </div>
                    </div>
                    <button class="apply-btn">상세보기</button>
                  </div>
                </div>
              </div>
            </section>
          </div>

          <!-- 우측 사이드바 -->
          <aside class="side-column">
            <!-- 실시간 인기 토픽 -->
            <div class="side-card reveal">
              <h3 class="side-title">⚡ 실시간 인기 토픽</h3>
              <ul class="topic-list">
                <li v-for="(topic, idx) in hotTopics" :key="topic.id" class="topic-item">
                  <span class="topic-rank">{{ idx + 1 }}</span>
                  <span class="topic-text">{{ topic.title }}</span>
                </li>
              </ul>
            </div>

            <!-- 공지사항 -->
            <div class="side-card reveal">
              <h3 class="side-title">📢 공지사항</h3>
              <ul class="notice-list">
                <li v-for="notice in notices" :key="notice.id" class="notice-item">
                  <span class="notice-text">{{ notice.title }}</span>
                  <span class="notice-date">{{ notice.date }}</span>
                </li>
              </ul>
            </div>
          </aside>
        </div>
      </main>
      <div v-if="isWriteModalOpen" class="write-modal-overlay" @click.self="closeWriteModal">
        <div class="write-modal-container">
          <h3 class="modal-title">어떤 글을 작성하시겠어요?</h3>

          <div class="modal-options">
            <button class="option-btn" @click="goToPage('/posts/create')">
              <span class="icon">📝</span><span class="text">게시글 작성</span>
            </button>
            <button class="option-btn" @click="goToPage('/posts/create')">
              <span class="icon">🗂️</span><span class="text">프로젝트 모집</span>
            </button>
            <button class="option-btn" @click="goToPage('/posts/create')">
              <span class="icon">💻</span><span class="text">스터디 모집</span>
            </button>
            <button class="option-btn" @click="goToPage('/posts/create')">
              <span class="icon">🏆</span><span class="text">공모전 팀원 모집</span>
            </button>
          </div>

          <button class="modal-cancel-btn" @click="closeWriteModal">취소</button>
        </div>
      </div>

    </div>
  </template>

<script setup>
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();
const searchQuery = ref('');
const currentFilter = ref('인기순');
const selectedBoard = ref('all');

const isWriteModalOpen = ref(false); // 모달 창 열림/닫힘 상태

const openWriteModal = () => {
  isWriteModalOpen.value = true;
};

const closeWriteModal = () => {
  isWriteModalOpen.value = false;
};

// 옵션 클릭 시 해당 경로로 이동하는 함수
const goToPage = (path) => {
  if (path.includes('/posts/create')) {
    const token = localStorage.getItem('access_token');
    if (!token) {
      alert("로그인이 필요합니다.");
      router.push('/login');
      return;
    }
  }
  closeWriteModal();
  router.push(path);
};

const categoryCards = [
  { id: 'all', name: '전체보기', icon: '🌐', color: '#64748b', postCount: 2540 },
  { id: 'tech', name: '직무별 게시판', icon: '💻', color: '#3b82f6', postCount: 1234 },
  { id: 'career', name: '커리어 게시판', icon: '🚀', color: '#10b981', postCount: 856 },
  { id: 'project', name: '프로젝트 공유 게시판', icon: '🤝', color: '#f59e0b', postCount: 432 }
];

const posts = ref([
  { id: 1, author: '박디자인', category: '기술토론', time: '1일 전', title: '사용자 경험을 높이는 둥근 모서리의 심리학', content: '최근 앱들은 갈수록 둥근 디자인을 선호합니다. 시각적 편안함과 안정감을 주는 곡선의 특징을 분석하고 실무 적용 팁을 공유합니다.', view_count: 21000, comments: 12 },
  { id: 2, author: '김개발', category: '기술토론', time: '2시간 전', title: 'FastAPI와 PostgreSQL 성능 최적화 전략', content: '실무에서 겪은 인덱싱 전략과 비동기 처리에 대한 노하우를 공유합니다. 대규모 트래픽 처리를 위한 설계를 알아봅니다.', view_count: 15400, comments: 28 },
]);

// 👇 이 배열을 script 안에 추가해 주세요 👇
const recentPosts = ref([
  { id: 10, author: '김철수', category: '기술토론', time: '방금 전', title: 'PostgreSQL 쿼리 튜닝 질문 드립니다.', content: '특정 쿼리에서 실행 시간이 너무 오래 걸리는데 인덱스 설정을 어떻게 해야 할까요?', view_count: 12, comments: 2 },
  { id: 9, author: '이영희', category: '커리어', time: '15분 전', title: '주니어 개발자 이직 시기 고민', content: '첫 직장에서 1년 정도 근무했는데, 기술 스택 확장을 위해 이직을 고려하는 게 맞을까요?', view_count: 85, comments: 12 },
]);

const hotTopics = ref([
  { id: 1, title: 'JWT 인증 vs Session 인증, 무엇이 더 나을까?' },
  { id: 2, title: 'WebSocket 채팅방 구현 시 레이스 컨디션 방지법' },
  { id: 3, title: 'DB 인덱스 설계 베스트 프랙티스' },
  { id: 4, title: 'React Query vs SWR 실전 비교' },
  { id: 5, title: 'Vue 3 Composition API 마이그레이션 후기' },
]);



const notices = ref([
  { id: 1, title: '커뮤니티 이용규칙 업데이트 안내', date: '04.10' },
  { id: 2, title: '4월 이벤트: 베스트 게시글 시상', date: '04.05' },
  { id: 3, title: '서버 점검 안내 (4/20 02:00~04:00)', date: '04.01' },
]);

// CommunityView.vue 의 스크립트 부분 수정 (필드명 매칭)
const filteredPosts = computed(() => {
  let result = Array.isArray(posts.value) ? [...posts.value] : [];

  if (searchQuery.value) {
    result = result.filter(p =>
      p.title.includes(searchQuery.value) ||
      p.content.includes(searchQuery.value)
    );
  }

  // 백엔드 스키마와 동일하게 view_count를 기준으로 정렬되도록 확인
  if (currentFilter.value === '인기순') {
    return result.sort((a, b) => (b.view_count || 0) - (a.view_count || 0));
  }

  return result.sort((a, b) => (b.id || 0) - (a.id || 0));
});
</script>

<style scoped>
.community-page-wrapper {
  background-color: transparent;
  font-family: 'Pretendard', sans-serif;
  letter-spacing: -0.03em;
}

/* 헤더 */
.contest-header {
  max-width: 1440px;
  margin: 0 auto;
  padding: 60px 40px 40px;
  text-align: left;
}

.contest-header .subtitle {
  color: #a68b6a;
  font-weight: 700;
  font-size: 12px;
  letter-spacing: 0.3em;
  text-transform: uppercase;
  margin-bottom: 10px;
}

.contest-header .title {
  font-size: 34px;
  font-weight: 800;
  color: #1a1a1a;
  line-height: 1.3;
  margin-bottom: 8px;
}

.contest-header h3 {
  font-size: 15px;
  color: #888;
  font-weight: 500;
}

/* 페이지 컨테이너 */
.page-main {
  max-width: 1440px;
  margin: 0 auto;
  padding: 0 40px 160px;
}

/* 검색/필터 */
.filter-wrapper {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 40px;
  background: #ffffff;
  border-radius: 28px;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.6);
}

.search-input {
  border: none;
  outline: none;
  background: transparent;
  width: 400px;
  font-size: 16px;
  font-weight: 500;
}

.filter-right {
  display: flex;
  align-items: center;
  gap: 24px;
}

.sort-options span {
  font-size: 14px;
  color: #bbb;
  cursor: pointer;
  font-weight: 700;
}

.sort-options .active {
  color: #5d4037;
}

.divider {
  color: #e5e5e5 !important;
  margin: 0 10px;
}

/* 글쓰기 버튼 */
.write-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #5d4037;
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 14px;
  font-size: 14px;
  font-weight: 800;
  cursor: pointer;
  transition: all 0.2s;
  box-shadow: 0 6px 20px rgba(93, 64, 55, 0.25);
}

.write-btn:hover {
  background: #3e2723;
  transform: translateY(-2px);
}

/* 섹션 타이틀 */
.section-title {
  font-size: 1.3rem;
  font-weight: 900;
  color: #111;
  margin-bottom: 24px;
  margin-top: 40px;
}

/* 2단 레이아웃 */
.content-layout {
  display: grid;
  grid-template-columns: 1fr 320px;
  gap: 30px;
  align-items: start;
}

.main-column {
  min-width: 0;
}

.side-column {
  width: 320px;
  display: flex;
  flex-direction: column;
  gap: 30px;
  position: sticky;
  /* top 값을 40px에서 100px 정도로 늘려줍니다. */
  /* 헤더 높이가 높다면 더 큰 값(예: 120px)으로 조절하세요. */
  top: 100px; 
  height: fit-content;
  
  /* z-index를 추가하여 혹시 다른 요소 뒤로 숨는 것을 방지합니다. */
  z-index: 10;
}

/* 사이드바 카드 */
.side-card {
  background: white;
  border-radius: 24px;
  padding: 24px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.03);
}

.side-title {
  font-size: 16px;
  font-weight: 900;
  color: #1a1a1a;
  margin-bottom: 18px;
}

/* 토픽 리스트 */
.topic-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.topic-item {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  cursor: pointer;
  transition: 0.2s;
}

.topic-item:hover .topic-text {
  color: #5d4037;
}

.topic-rank {
  flex-shrink: 0;
  width: 22px;
  height: 22px;
  background: #f8f6f3;
  color: #a68b6a;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 900;
}

.topic-text {
  font-size: 13px;
  color: #444;
  font-weight: 600;
  line-height: 1.5;
}

/* 공지 리스트 */
.notice-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.notice-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  padding-bottom: 12px;
  border-bottom: 1px solid #f5f5f5;
}

.notice-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.notice-text {
  font-size: 13px;
  color: #444;
  font-weight: 600;
  flex: 1;
}

.notice-date {
  font-size: 11px;
  color: #bbb;
  font-weight: 700;
  flex-shrink: 0;
}

/* 카테고리 카드 */
.category-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  width: 100%;
}

.category-card-fixed {
  min-width: 0;
  background: white;
  border: 1px solid transparent;
  border-radius: 24px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.03);
  padding: 24px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.category-card-fixed:hover {
  transform: translateY(-6px);
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.06);
}

.category-card-fixed.active {
  border-color: #5d4037;
}

.icon-box {
  width: 44px;
  height: 44px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.cat-info {
  margin-top: 18px;
}

.cat-name {
  font-size: 15px;
  font-weight: 800;
  color: #1f2937;
  margin-bottom: 6px;
}

.cat-count {
  display: inline-block;
  font-size: 11px;
  font-weight: 700;
  color: #a68b6a;
  background: #fdfaf7;
  padding: 4px 10px;
  border-radius: 6px;
}

/* 인기 게시글 카드 (글래스) */
.card {
  background: rgb(255, 255, 255);
  border-radius: 28px;
  border: 1px solid rgb(250, 250, 250);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}

.post-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
  margin-top: 10px;
}

.post-card {
  display: flex;
  flex-direction: column;
  transition: transform 0.3s ease;
  background: #ffffff;
}

.post-card:hover {
  transform: translateY(-6px);
}

.card-body {
  padding: 32px;
  flex: 1;
}

.card-top-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.author-profile {
  display: flex;
  align-items: center;
  gap: 12px;
}

.author-avatar {
  width: 40px;
  height: 40px;
  background: #f8f6f3;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 900;
  color: #a68b6a;
}

.author-details {
  display: flex;
  flex-direction: column;
}

.author-details .name {
  font-size: 13px;
  font-weight: 800;
  color: #333;
}

.author-details .category-tag {
  font-size: 11px;
  color: #a68b6a;
  font-weight: 700;
}

.time-badge {
  background: #f8f6f3;
  padding: 5px 15px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 800;
  color: #a68b6a;
}

.post-title {
  font-size: 19px;
  font-weight: 800;
  color: #5d4037;
  line-height: 1.4;
  margin-bottom: 12px;
}

.post-summary {
  font-size: 14px;
  color: #666;
  line-height: 1.7;
  margin-bottom: 24px;
  height: 48px;
  overflow: hidden;
}

.card-footer {
  display: flex;
  gap: 40px;
  padding-top: 20px;
  border-top: 1px solid rgba(0, 0, 0, 0.05);
}

.footer-item {
  display: flex;
  flex-direction: column;
}

.footer-item .label {
  font-size: 11px;
  color: #bbb;
  margin-bottom: 5px;
  font-weight: 700;
}

.footer-item .value {
  font-size: 14px;
  color: #555;
  font-weight: 800;
}

.card-action {
  padding: 0 32px 32px;
}

.apply-btn {
  width: 100%;
  background: #f8f6f3;
  border: none;
  padding: 16px;
  border-radius: 18px;
  color: #5d4037;
  font-size: 14px;
  font-weight: 800;
  cursor: pointer;
  transition: all 0.2s;
}

.apply-btn:hover {
  background: #5d4037;
  color: white;
}

/* 반응형 */
@media (max-width: 1100px) {
  .content-layout {
    grid-template-columns: 1fr;
  }

  .side-column {
    position: static;
  }
}

/* 애니메이션 */
.reveal {
  animation: reveal 0.8s ease-out forwards;
}

@keyframes reveal {
  from {
    opacity: 0;
    transform: translateY(20px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 🟢 모달(팝업창) 디자인 🟢 */
.write-modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.4);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.write-modal-container {
  background: #ffffff;
  width: 380px;
  border-radius: 32px;
  padding: 30px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.1);
  animation: popIn 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.modal-title {
  font-size: 18px;
  font-weight: 800;
  color: #333;
  margin-bottom: 24px;
  text-align: center;
}

.modal-options {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 24px;
}

.option-btn {
  display: flex;
  align-items: center;
  gap: 16px;
  width: 100%;
  padding: 18px 24px;
  border-radius: 20px;
  border: 1px solid #f0f0f0;
  background: white;
  cursor: pointer;
  transition: all 0.2s;
}

.option-btn:hover {
  background: #fdfaf7;
  border-color: #5d4037;
  transform: translateY(-2px);
}

.option-btn .icon {
  font-size: 22px;
}

.option-btn .text {
  font-size: 16px;
  font-weight: 700;
  color: #444;
}

.modal-cancel-btn {
  width: 100%;
  padding: 16px;
  border-radius: 20px;
  background: #f1f3f5;
  color: #666;
  font-weight: 800;
  font-size: 15px;
  border: none;
  cursor: pointer;
  transition: background 0.2s;
}

.modal-cancel-btn:hover {
  background: #e9ecef;
}

@keyframes popIn {
  from {
    opacity: 0;
    transform: scale(0.95) translateY(10px);
  }

  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}
</style>
