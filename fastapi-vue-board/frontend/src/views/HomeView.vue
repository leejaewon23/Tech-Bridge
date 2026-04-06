<template>
  <main>
    <!-- Hero Section -->
    <section class="hero">
      <div class="hero-inner">
        <h1 class="hero-title">
          IT 개발자를 위한<br />
          <span class="hero-title-gradient">통합 커리어 플랫폼</span>
        </h1>
        <p class="hero-subtitle">채용 공고, 공모전, 커뮤니티까지 한 곳에서</p>

        <div class="search-box">
          <svg class="search-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#9ca3af" stroke-width="2">
            <circle cx="11" cy="11" r="8" />
            <path d="m21 21-4.35-4.35" />
          </svg>
          <input
            v-model="searchQuery"
            type="text"
            placeholder="채용 공고, 공모전, 게시글을 검색해보세요"
            class="search-input"
            @keyup.enter="handleSearch"
          />
          <button class="search-btn" @click="handleSearch">검색</button>
        </div>

        <div class="popular-searches">
          <span class="popular-label">인기 검색어:</span>
          <button
            v-for="tag in popularTags"
            :key="tag"
            class="popular-tag"
            @click="searchQuery = tag"
          >
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="11" cy="11" r="8" />
              <path d="m21 21-4.35-4.35" />
            </svg>
            {{ tag }}
          </button>
        </div>
      </div>
    </section>

    <!-- Content Section -->
    <section class="content-section">
      <div class="content-inner">
        <div class="columns">

          <!-- 최근 게시글 -->
          <div class="column">
            <div class="column-header">
              <div class="column-title">
                <span class="column-icon">📝</span>
                <div>
                  <h2>최근 게시글</h2>
                  <p class="column-desc">커뮤니티 지식 공유</p>
                </div>
              </div>
              <RouterLink to="/posts" class="more-link">더보기 →</RouterLink>
            </div>

            <div class="post-list">
              <div v-for="post in recentPosts" :key="post.id" class="post-card">
                <div class="post-meta">
                  <div class="post-avatar" :style="{ background: post.avatarColor }">
                    {{ post.author[0] }}
                  </div>
                  <span class="post-author">{{ post.author }}</span>
                  <span class="post-category">{{ post.category }}</span>
                  <span class="post-time">{{ post.time }}</span>
                </div>
                <h3 class="post-title">{{ post.title }}</h3>
                <p class="post-content">{{ post.content }}</p>
                <div class="post-tags">
                  <span v-for="tag in post.tags" :key="tag" class="tag">#{{ tag }}</span>
                </div>
                <div class="post-footer">
                  <div class="post-stats">
                    <span class="stat">
                      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3H14z" />
                        <path d="M7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3" />
                      </svg>
                      {{ post.likes }}
                    </span>
                    <span class="stat">
                      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
                      </svg>
                      {{ post.comments }}
                    </span>
                  </div>
                  <button class="bookmark-btn">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16z" />
                    </svg>
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- 채용 공고 -->
          <div class="column">
            <div class="column-header">
              <div class="column-title">
                <span class="column-icon">💼</span>
                <div>
                  <h2>채용 공고</h2>
                  <p class="column-desc">최신 IT 채용 정보</p>
                </div>
              </div>
              <RouterLink to="/jobs" class="more-link">더보기 →</RouterLink>
            </div>

            <div class="job-list">
              <div v-for="job in jobPostings" :key="job.id" class="job-card">
                <div class="job-logo">
                  <img :src="job.logo" :alt="job.company" @error="handleImgError" />
                </div>
                <div class="job-info">
                  <div class="job-company-row">
                    <span class="job-company">{{ job.company }}</span>
                    <span v-if="job.isNew" class="badge-new">NEW</span>
                  </div>
                  <p class="job-title">{{ job.title }}</p>
                  <div class="job-tags">
                    <span v-for="tag in job.tags" :key="tag" class="tech-tag">{{ tag }}</span>
                  </div>
                  <div class="job-details">
                    <span class="job-detail">
                      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z" />
                        <circle cx="12" cy="10" r="3" />
                      </svg>
                      {{ job.location }}
                    </span>
                    <span class="job-detail">
                      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <line x1="12" y1="1" x2="12" y2="23" /><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6" />
                      </svg>
                      {{ job.salary }}
                    </span>
                    <span class="job-detail">
                      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <rect width="18" height="18" x="3" y="4" rx="2" ry="2" /><line x1="16" x2="16" y1="2" y2="6" /><line x1="8" x2="8" y1="2" y2="6" /><line x1="3" x2="21" y1="10" y2="10" />
                      </svg>
                      {{ job.experience }}
                    </span>
                    <span class="badge-dday">D-{{ job.dday }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- 공모전 -->
          <div class="column">
            <div class="column-header">
              <div class="column-title">
                <span class="column-icon">🏆</span>
                <div>
                  <h2>공모전</h2>
                  <p class="column-desc">진행중인 공모전</p>
                </div>
              </div>
              <RouterLink to="/contests" class="more-link">더보기 →</RouterLink>
            </div>

            <div class="contest-list">
              <div v-for="contest in contests" :key="contest.id" class="contest-card">
                <div class="contest-logo">
                  <img :src="contest.logo" :alt="contest.company" @error="handleImgError" />
                </div>
                <div class="contest-info">
                  <div class="contest-company-row">
                    <span class="contest-company">{{ contest.company }}</span>
                    <span v-if="contest.isNew" class="badge-new">NEW</span>
                  </div>
                  <p class="contest-title">{{ contest.title }}</p>
                  <div class="contest-tags">
                    <span v-for="tag in contest.tags" :key="tag" class="tech-tag">{{ tag }}</span>
                  </div>
                  <div class="contest-details">
                    <span class="contest-prize">
                      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#f59e0b" stroke-width="2">
                        <circle cx="12" cy="8" r="6" /><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11" />
                      </svg>
                      총 {{ contest.prize }}
                    </span>
                    <span class="contest-dday">
                      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <rect width="18" height="18" x="3" y="4" rx="2" ry="2" /><line x1="16" x2="16" y1="2" y2="6" /><line x1="8" x2="8" y1="2" y2="6" /><line x1="3" x2="21" y1="10" y2="10" />
                      </svg>
                      D-{{ contest.dday }}
                    </span>
                    <span class="contest-participants">
                      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" /><circle cx="9" cy="7" r="4" /><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75" />
                      </svg>
                      {{ contest.participants }}명 참여
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>

        </div>
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink } from 'vue-router'

const searchQuery = ref('')

const popularTags = ['JWT 인증', 'DB 설계', 'React CRUD', '백엔드 채용', 'AI 공모전']

const handleSearch = () => {
  if (searchQuery.value.trim()) {
    console.log('검색:', searchQuery.value)
  }
}

const handleImgError = (e) => {
  e.target.style.display = 'none'
  e.target.parentElement.style.background = '#e5e7eb'
}

const recentPosts = ref([
  {
    id: 1,
    author: '김개발',
    avatarColor: '#dbeafe',
    category: '개발',
    time: '2시간 전',
    title: 'JWT 토큰 인증 구현 시 주의사항 공유',
    content: 'JWT 로그인/회원가입을 구현하면서 겪은 시행착오를 공유합니다. 특히 토큰 만료 시간 설정과 Refresh Toke...',
    tags: ['JWT', '인증', '보안'],
    likes: 42,
    comments: 3,
  },
  {
    id: 2,
    author: '박백엔드',
    avatarColor: '#dcfce7',
    category: '데이터베이스',
    time: '5시간 전',
    title: 'DB 설계 시 정규화는 어디까지 해야 할까?',
    content: '프로젝트 초반 DB 설계할 때 항상 고민되는 정규화 수준에 대해 이야기해봐요. 3NF까지가 실용적인지...',
    tags: ['DB', '설계', 'SQL'],
    likes: 28,
    comments: 7,
  },
])

const jobPostings = ref([
  {
    id: 1,
    company: '네이버',
    logo: 'https://upload.wikimedia.org/wikipedia/commons/thumb/2/23/Naver_Logotype.svg/320px-Naver_Logotype.svg.png',
    isNew: true,
    title: '백엔드 개발자 (관리자 등록/수정/삭제 시스템)',
    tags: ['Java', 'Spring', 'MySQL'],
    location: '경기 성남',
    salary: '연봉 5,000~7,0...',
    experience: '경력 3년↑',
    dday: 7,
  },
  {
    id: 2,
    company: '카카오',
    logo: 'https://upload.wikimedia.org/wikipedia/commons/thumb/e/e3/KakaoTalk_logo.svg/240px-KakaoTalk_logo.svg.png',
    isNew: true,
    title: '프론트엔드 개발자 (게시글 CRUD 구현)',
    tags: ['React', 'TypeScript', 'Next.js'],
    location: '서울 강남',
    salary: '연봉 6,000~9,0...',
    experience: '경력 2년↑',
    dday: 14,
  },
])

const contests = ref([
  {
    id: 1,
    company: 'Google',
    logo: 'https://upload.wikimedia.org/wikipedia/commons/thumb/2/2f/Google_2015_logo.svg/320px-Google_2015_logo.svg.png',
    isNew: true,
    title: '2025 AI/ML 챌린지 - 차세대 인공지능 모델 개발',
    tags: ['AI/ML', '딥러닝', 'Python'],
    prize: '5,000만원',
    dday: 7,
    participants: 1234,
  },
  {
    id: 2,
    company: '네이버',
    logo: 'https://upload.wikimedia.org/wikipedia/commons/thumb/2/23/Naver_Logotype.svg/320px-Naver_Logotype.svg.png',
    isNew: true,
    title: '웹 서비스 개발 공모전',
    tags: ['웹개발', 'React', 'Node.js'],
    prize: '3,000만원',
    dday: 14,
    participants: 892,
  },
])
</script>

<style scoped>
/* Hero */
.hero {
  background: linear-gradient(160deg, #eef2ff 0%, #e0e7ff 50%, #ede9fe 100%);
  padding: 80px 24px 100px;
}

.hero-inner {
  max-width: 720px;
  margin: 0 auto;
  text-align: center;
}

.hero-title {
  font-size: 48px;
  font-weight: 800;
  line-height: 1.2;
  letter-spacing: -1px;
  color: #111827;
  margin-bottom: 16px;
}

.hero-title-gradient {
  background: linear-gradient(135deg, #3b82f6, #6366f1, #8b5cf6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.hero-subtitle {
  font-size: 17px;
  color: #6b7280;
  margin-bottom: 36px;
}

.search-box {
  display: flex;
  align-items: center;
  background: #ffffff;
  border: 1.5px solid #e5e7eb;
  border-radius: 14px;
  padding: 6px 6px 6px 16px;
  gap: 10px;
  box-shadow: 0 4px 24px rgba(79, 70, 229, 0.08);
  margin-bottom: 20px;
}

.search-icon {
  flex-shrink: 0;
}

.search-input {
  flex: 1;
  border: none;
  outline: none;
  font-size: 15px;
  color: #111827;
  background: transparent;
}

.search-input::placeholder {
  color: #9ca3af;
}

.search-btn {
  padding: 10px 24px;
  background: #3b82f6;
  color: #ffffff;
  border: none;
  border-radius: 10px;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.15s;
  white-space: nowrap;
}

.search-btn:hover {
  background: #2563eb;
}

.popular-searches {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  justify-content: center;
}

.popular-label {
  font-size: 13px;
  color: #6b7280;
  font-weight: 500;
}

.popular-tag {
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 6px 12px;
  background: rgba(255, 255, 255, 0.7);
  border: 1px solid #e5e7eb;
  border-radius: 20px;
  font-size: 13px;
  color: #374151;
  cursor: pointer;
  transition: all 0.15s;
  font-weight: 500;
}

.popular-tag:hover {
  background: #ffffff;
  border-color: #3b82f6;
  color: #3b82f6;
}

/* Content Section */
.content-section {
  padding: 60px 24px 80px;
  background: #f9fafb;
}

.content-inner {
  max-width: 1200px;
  margin: 0 auto;
}

.columns {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 28px;
}

.column {
  background: #ffffff;
  border-radius: 16px;
  padding: 24px;
  border: 1px solid #e5e7eb;
}

.column-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  margin-bottom: 20px;
}

.column-title {
  display: flex;
  align-items: center;
  gap: 10px;
}

.column-icon {
  font-size: 24px;
}

.column-title h2 {
  font-size: 17px;
  font-weight: 700;
  color: #111827;
  margin-bottom: 2px;
}

.column-desc {
  font-size: 12px;
  color: #9ca3af;
}

.more-link {
  font-size: 13px;
  color: #3b82f6;
  text-decoration: none;
  font-weight: 500;
  white-space: nowrap;
  padding-top: 2px;
}

.more-link:hover {
  text-decoration: underline;
}

/* Post Cards */
.post-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.post-card {
  padding: 16px;
  border: 1px solid #f3f4f6;
  border-radius: 10px;
  background: #fafafa;
  transition: border-color 0.15s;
  cursor: pointer;
}

.post-card:hover {
  border-color: #dbeafe;
  background: #eff6ff;
}

.post-meta {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 8px;
}

.post-avatar {
  width: 26px;
  height: 26px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 700;
  color: #3730a3;
  flex-shrink: 0;
}

.post-author {
  font-size: 13px;
  font-weight: 600;
  color: #374151;
}

.post-category {
  font-size: 11px;
  background: #e0e7ff;
  color: #4338ca;
  padding: 1px 7px;
  border-radius: 4px;
  font-weight: 500;
}

.post-time {
  font-size: 11px;
  color: #9ca3af;
  margin-left: auto;
}

.post-title {
  font-size: 14px;
  font-weight: 700;
  color: #111827;
  margin-bottom: 4px;
  line-height: 1.4;
}

.post-content {
  font-size: 12px;
  color: #6b7280;
  line-height: 1.5;
  margin-bottom: 8px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.post-tags {
  display: flex;
  gap: 4px;
  flex-wrap: wrap;
  margin-bottom: 10px;
}

.tag {
  font-size: 11px;
  color: #6b7280;
  background: #f3f4f6;
  padding: 2px 6px;
  border-radius: 4px;
}

.post-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.post-stats {
  display: flex;
  gap: 12px;
}

.stat {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 12px;
  color: #6b7280;
}

.bookmark-btn {
  border: none;
  background: transparent;
  cursor: pointer;
  color: #9ca3af;
  display: flex;
  align-items: center;
  padding: 2px;
  transition: color 0.15s;
}

.bookmark-btn:hover {
  color: #3b82f6;
}

/* Job Cards */
.job-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.job-card {
  display: flex;
  gap: 12px;
  padding: 14px;
  border: 1px solid #f3f4f6;
  border-radius: 10px;
  background: #fafafa;
  cursor: pointer;
  transition: border-color 0.15s;
}

.job-card:hover {
  border-color: #dbeafe;
  background: #eff6ff;
}

.job-logo {
  width: 52px;
  height: 52px;
  border-radius: 10px;
  background: #f3f4f6;
  flex-shrink: 0;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.job-logo img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  padding: 6px;
}

.job-info {
  flex: 1;
  min-width: 0;
}

.job-company-row {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 2px;
}

.job-company {
  font-size: 13px;
  font-weight: 700;
  color: #111827;
}

.badge-new {
  font-size: 10px;
  font-weight: 700;
  background: #fee2e2;
  color: #dc2626;
  padding: 1px 5px;
  border-radius: 4px;
}

.job-title {
  font-size: 13px;
  color: #374151;
  margin-bottom: 6px;
  line-height: 1.4;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.job-tags,
.contest-tags {
  display: flex;
  gap: 4px;
  flex-wrap: wrap;
  margin-bottom: 6px;
}

.tech-tag {
  font-size: 11px;
  color: #374151;
  background: #e5e7eb;
  padding: 2px 7px;
  border-radius: 4px;
  font-weight: 500;
}

.job-details {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.job-detail {
  display: flex;
  align-items: center;
  gap: 3px;
  font-size: 11px;
  color: #6b7280;
}

.badge-dday {
  font-size: 11px;
  font-weight: 700;
  background: #fee2e2;
  color: #dc2626;
  padding: 2px 7px;
  border-radius: 4px;
  margin-left: auto;
}

/* Contest Cards */
.contest-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.contest-card {
  display: flex;
  gap: 12px;
  padding: 14px;
  border: 1px solid #f3f4f6;
  border-radius: 10px;
  background: #fafafa;
  cursor: pointer;
  transition: border-color 0.15s;
}

.contest-card:hover {
  border-color: #dbeafe;
  background: #eff6ff;
}

.contest-logo {
  width: 52px;
  height: 52px;
  border-radius: 10px;
  background: #f3f4f6;
  flex-shrink: 0;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.contest-logo img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  padding: 6px;
}

.contest-info {
  flex: 1;
  min-width: 0;
}

.contest-company-row {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 2px;
}

.contest-company {
  font-size: 13px;
  font-weight: 700;
  color: #111827;
}

.contest-title {
  font-size: 13px;
  color: #374151;
  margin-bottom: 6px;
  line-height: 1.4;
}

.contest-details {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.contest-prize {
  display: flex;
  align-items: center;
  gap: 3px;
  font-size: 12px;
  font-weight: 700;
  color: #d97706;
}

.contest-dday {
  display: flex;
  align-items: center;
  gap: 3px;
  font-size: 11px;
  color: #6b7280;
}

.contest-participants {
  display: flex;
  align-items: center;
  gap: 3px;
  font-size: 11px;
  color: #6b7280;
}

/* Responsive */
@media (max-width: 900px) {
  .columns {
    grid-template-columns: 1fr;
  }

  .hero-title {
    font-size: 32px;
  }
}
</style>
