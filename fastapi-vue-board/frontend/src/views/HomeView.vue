<template>
  <main class="home-page">
    <section class="hero-section">
      <div class="hero-grid page-shell">
        <div class="hero-copy reveal" style="--index: 0">
          <span class="eyebrow">Developer Career Radar</span>
          <h1 class="hero-title">
            개발자 커리어 흐름을
            <span>한 화면에서 읽는 메인 보드</span>
          </h1>
          <p class="hero-subtitle">
            채용, 공모전, 커뮤니티 글이 따로 흩어지지 않도록 지금 중요한 정보만 압축해 보여줍니다.
            급하게 찾는 순간에도 바로 행동으로 이어질 수 있게 구성했습니다.
          </p>

          <div class="search-shell double-shell">
            <div class="double-core search-box">
              <svg class="search-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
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
              <button class="search-btn" @click="handleSearch">
                지금 찾기
                <span class="btn-icon">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M5 12h14" />
                    <path d="m13 5 7 7-7 7" />
                  </svg>
                </span>
              </button>
            </div>
          </div>

          <div class="popular-searches">
            <span class="popular-label">바로 탐색하기</span>
            <button
              v-for="tag in popularTags"
              :key="tag"
              class="popular-tag"
              @click="searchQuery = tag"
            >
              {{ tag }}
            </button>
          </div>

          <div class="hero-actions">
            <RouterLink to="/jobs" class="primary-cta">
              인기 채용 보기
              <span class="btn-icon">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                  <path d="M5 12h14" />
                  <path d="m13 5 7 7-7 7" />
                </svg>
              </span>
            </RouterLink>
            <RouterLink to="/posts" class="secondary-cta">오늘 게시글 둘러보기</RouterLink>
          </div>
        </div>

        <div class="hero-stack">
          <article class="double-shell signal-card reveal" style="--index: 1">
            <div class="double-core signal-core">
              <div class="signal-header">
                <div>
                  <p class="signal-label">오늘의 집중 영역</p>
                  <h2>백엔드 채용 · AI 공모전 · 인증 구조</h2>
                </div>
                <span class="signal-badge">실시간 보드</span>
              </div>

              <div class="signal-list">
                <div class="signal-item">
                  <span class="signal-kicker">채용 급상승</span>
                  <strong>Spring, FastAPI, TypeScript 포지션이 빠르게 늘고 있어요.</strong>
                  <p>서울과 판교 중심 포지션이 많고, 2~5년차 경력 수요가 두드러집니다.</p>
                </div>
                <div class="signal-item">
                  <span class="signal-kicker">커뮤니티 화제</span>
                  <strong>JWT 인증과 DB 설계 글의 반응이 가장 활발합니다.</strong>
                  <p>실무형 구현 팁과 설계 트레이드오프를 찾는 사용자가 많습니다.</p>
                </div>
                <div class="signal-item">
                  <span class="signal-kicker">지금 참여할 만한 공모전</span>
                  <strong>AI/ML 챌린지와 웹 서비스 빌드 트랙이 마감 임박이에요.</strong>
                  <p>이번 주 안에 지원할 수 있는 공모전만 추려서 바로 연결합니다.</p>
                </div>
              </div>
            </div>
          </article>

          <div class="metric-grid">
            <article
              v-for="(metric, index) in heroMetrics"
              :key="metric.label"
              class="double-shell metric-card reveal"
              :style="{ '--index': index + 2 }"
            >
              <div class="double-core metric-core">
                <span class="metric-label">{{ metric.label }}</span>
                <strong class="metric-value">{{ metric.value }}</strong>
                <p class="metric-detail">{{ metric.detail }}</p>
              </div>
            </article>
          </div>
        </div>
      </div>
    </section>

    <section class="dashboard-section page-shell">
      <div class="section-head reveal" style="--index: 0">
        <div>
          <span class="eyebrow">Curated Feed</span>
          <h2>지금 바로 확인해야 할 세 가지</h2>
        </div>
        <p>
          정보량은 많지만 피로감은 줄이도록, 메인 페이지를 탐색용 대시보드처럼 다시 구성했습니다.
        </p>
      </div>

      <div class="dashboard-grid">
        <article class="double-shell panel panel-posts reveal" style="--index: 1">
          <div class="double-core panel-core">
            <div class="panel-header">
              <div>
                <span class="panel-kicker">Community</span>
                <h3>최근 게시글</h3>
              </div>
              <RouterLink to="/posts" class="panel-link">게시판 더보기</RouterLink>
            </div>

            <div class="post-list">
              <article v-for="post in recentPosts" :key="post.id" class="feed-card">
                <div class="feed-meta">
                  <div class="post-author-wrap">
                    <div class="post-avatar" :style="{ background: post.avatarColor }">
                      {{ post.author[0] }}
                    </div>
                    <div>
                      <strong>{{ post.author }}</strong>
                      <span>{{ post.category }}</span>
                    </div>
                  </div>
                  <time>{{ post.time }}</time>
                </div>
                <h4>{{ post.title }}</h4>
                <p>{{ post.content }}</p>
                <div class="tag-row">
                  <span v-for="tag in post.tags" :key="tag" class="chip">#{{ tag }}</span>
                </div>
                <div class="feed-footer">
                  <span>좋아요 {{ post.likes }}</span>
                  <span>댓글 {{ post.comments }}</span>
                </div>
              </article>
            </div>
          </div>
        </article>

        <article class="double-shell panel panel-jobs reveal" style="--index: 2">
          <div class="double-core panel-core">
            <div class="panel-header">
              <div>
                <span class="panel-kicker">Jobs</span>
                <h3>추천 채용 공고</h3>
              </div>
              <RouterLink to="/jobs" class="panel-link">채용 더보기</RouterLink>
            </div>

            <div class="job-list">
              <article v-for="job in jobPostings" :key="job.id" class="feed-card job-card">
                <div class="brand-row">
                  <div class="brand-logo">
                    <img :src="job.logo" :alt="`${job.company} 로고`" loading="lazy" decoding="async" @error="handleImgError" />
                  </div>
                  <div>
                    <div class="brand-head">
                      <strong>{{ job.company }}</strong>
                      <span v-if="job.isNew" class="mini-badge">NEW</span>
                    </div>
                    <p>{{ job.title }}</p>
                  </div>
                </div>
                <div class="tag-row">
                  <span v-for="tag in job.tags" :key="tag" class="chip chip-dark">{{ tag }}</span>
                </div>
                <div class="detail-row">
                  <span>{{ job.location }}</span>
                  <span>{{ job.salary }}</span>
                  <span>{{ job.experience }}</span>
                  <strong>D-{{ job.dday }}</strong>
                </div>
              </article>
            </div>
          </div>
        </article>

        <article class="double-shell panel panel-contests reveal" style="--index: 3">
          <div class="double-core panel-core">
            <div class="panel-header">
              <div>
                <span class="panel-kicker">Contests</span>
                <h3>이번 주 공모전</h3>
              </div>
              <RouterLink to="/contests" class="panel-link">공모전 더보기</RouterLink>
            </div>

            <div class="contest-list">
              <article v-for="contest in contests" :key="contest.id" class="feed-card contest-card">
                <div class="brand-row">
                  <div class="brand-logo">
                    <img :src="contest.logo" :alt="`${contest.company} 로고`" loading="lazy" decoding="async" @error="handleImgError" />
                  </div>
                  <div>
                    <div class="brand-head">
                      <strong>{{ contest.company }}</strong>
                      <span v-if="contest.isNew" class="mini-badge">HOT</span>
                    </div>
                    <p>{{ contest.title }}</p>
                  </div>
                </div>
                <div class="tag-row">
                  <span v-for="tag in contest.tags" :key="tag" class="chip">{{ tag }}</span>
                </div>
                <div class="detail-row">
                  <span>총상금 {{ contest.prize }}</span>
                  <span>D-{{ contest.dday }}</span>
                  <span>{{ contest.participants }}명 참여</span>
                </div>
              </article>
            </div>
          </div>
        </article>

        <aside class="double-shell panel panel-brief reveal" style="--index: 4">
          <div class="double-core panel-core brief-core">
            <div class="panel-header">
              <div>
                <span class="panel-kicker">Quick Brief</span>
                <h3>오늘의 탐색 루틴</h3>
              </div>
            </div>

            <div class="brief-list">
              <div v-for="brief in quickBriefs" :key="brief.title" class="brief-item">
                <span>{{ brief.step }}</span>
                <strong>{{ brief.title }}</strong>
                <p>{{ brief.description }}</p>
              </div>
            </div>

            <div class="brief-cta">
              <p>급하게 지원 준비 중이라면 최신 글과 마감 임박 공고부터 확인해보세요.</p>
              <RouterLink to="/register" class="primary-cta full-width">
                개인 보드 만들기
                <span class="btn-icon">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M5 12h14" />
                    <path d="m13 5 7 7-7 7" />
                  </svg>
                </span>
              </RouterLink>
            </div>
          </div>
        </aside>
      </div>
    </section>
  </main>
</template>

<script setup>
import { nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { RouterLink } from 'vue-router'

const searchQuery = ref('')

const popularTags = ['JWT 인증', 'DB 설계', 'React CRUD', '백엔드 채용', 'AI 공모전']

const heroMetrics = [
  { label: '오늘 열린 포지션', value: '128', detail: '백엔드와 프론트엔드 중심으로 빠르게 갱신' },
  { label: '이번 주 마감 공모전', value: '07', detail: '마감 임박 공모전만 따로 추려서 확인 가능' },
  { label: '지금 반응 높은 글', value: '24', detail: '실무 구현 팁이 많은 게시글이 상단에 노출' },
]

const quickBriefs = [
  {
    step: '01',
    title: '마감 임박 공고부터 확인',
    description: '이번 주 안에 지원 가능한 공고와 공모전을 먼저 보여줘서 우선순위를 빠르게 잡을 수 있습니다.',
  },
  {
    step: '02',
    title: '실무형 게시글로 감 잡기',
    description: '지원 전에 필요한 인증, CRUD, 데이터베이스 설계 글을 함께 둘러보며 기술 감각을 정리합니다.',
  },
  {
    step: '03',
    title: '개인 보드로 저장',
    description: '관심 공고와 글을 따로 모아두고 준비 상태에 맞춰 반복해서 확인할 수 있습니다.',
  },
]

const handleSearch = () => {
  if (searchQuery.value.trim()) {
    console.log('검색:', searchQuery.value)
  }
}

const handleImgError = (event) => {
  event.target.style.display = 'none'
  event.target.parentElement.classList.add('logo-fallback')
}

const recentPosts = ref([
  {
    id: 1,
    author: '하윤서',
    avatarColor: 'linear-gradient(135deg, #d6e4ff, #f3f5ff)',
    category: '인증',
    time: '2시간 전',
    title: 'JWT 토큰 인증 구현에서 가장 자주 놓치는 흐름 정리',
    content: '로그인 이후 토큰 갱신 주기와 만료 처리에서 생기는 혼선을 실제 구현 순서대로 정리했습니다.',
    tags: ['JWT', '인증', '보안'],
    likes: 42,
    comments: 3,
  },
  {
    id: 2,
    author: '박도현',
    avatarColor: 'linear-gradient(135deg, #d7f6e6, #effcf4)',
    category: '데이터베이스',
    time: '5시간 전',
    title: '실무 프로젝트에서 정규화를 어디까지 가져가면 좋은지 이야기해봅니다',
    content: '초기 속도와 이후 유지보수 사이에서 어느 수준까지 정규화하면 좋은지 사례 중심으로 공유합니다.',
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
    title: '백엔드 개발자 · 관리자 등록 및 운영 시스템',
    tags: ['Java', 'Spring', 'MySQL'],
    location: '경기 성남',
    salary: '연봉 5,000만~7,000만',
    experience: '경력 3년 이상',
    dday: 7,
  },
  {
    id: 2,
    company: '카카오',
    logo: 'https://upload.wikimedia.org/wikipedia/commons/thumb/e/e3/KakaoTalk_logo.svg/240px-KakaoTalk_logo.svg.png',
    isNew: true,
    title: '프론트엔드 개발자 · 게시글 작성 경험 개선',
    tags: ['React', 'TypeScript', 'Next.js'],
    location: '서울 강남',
    salary: '연봉 6,000만~9,000만',
    experience: '경력 2년 이상',
    dday: 14,
  },
])

const contests = ref([
  {
    id: 1,
    company: 'Google',
    logo: 'https://upload.wikimedia.org/wikipedia/commons/thumb/2/2f/Google_2015_logo.svg/320px-Google_2015_logo.svg.png',
    isNew: true,
    title: '2025 AI/ML 챌린지 · 실전 모델 문제 해결 트랙',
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
    title: '웹 서비스 개발 공모전 · 사용자 경험 개선 프로젝트',
    tags: ['웹개발', 'React', 'Node.js'],
    prize: '3,000만원',
    dday: 14,
    participants: 892,
  },
])

let observer

onMounted(async () => {
  await nextTick()

  observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible')
          observer.unobserve(entry.target)
        }
      })
    },
    { threshold: 0.18 },
  )

  document.querySelectorAll('.reveal').forEach((element) => {
    observer.observe(element)
  })
})

onBeforeUnmount(() => {
  observer?.disconnect()
})
</script>

<style scoped>
.home-page {
  position: relative;
  padding-bottom: 6rem;
}

.page-shell {
  width: min(1200px, calc(100% - 32px));
  margin: 0 auto;
}

.hero-section {
  padding: 8.5rem 0 3rem;
}

.hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.08fr) minmax(320px, 0.92fr);
  gap: 1.5rem;
  align-items: start;
}

.hero-copy {
  padding: 2rem 0 1rem;
}

.eyebrow {
  display: inline-flex;
  align-items: center;
  padding: 0.5rem 0.9rem;
  border-radius: 999px;
  background: rgba(196, 142, 102, 0.12);
  border: 1px solid rgba(196, 142, 102, 0.18);
  color: var(--color-accent);
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.16em;
  text-transform: uppercase;
}

.hero-title,
.section-head h2,
.panel-header h3,
.signal-header h2,
.feed-card h4 {
  text-wrap: balance;
  word-break: keep-all;
}

.hero-title {
  max-width: 10ch;
  margin-top: 1.35rem;
  font-family: var(--font-display);
  font-size: clamp(3.4rem, 7vw, 5.8rem);
  font-weight: 700;
  line-height: 0.96;
  letter-spacing: -0.06em;
  color: var(--color-ink);
}

.hero-title span {
  display: block;
  margin-top: 0.55rem;
  color: var(--color-accent);
}

.hero-subtitle {
  max-width: 37rem;
  margin-top: 1.4rem;
  color: var(--color-muted);
  font-size: 1.04rem;
  line-height: 1.8;
  word-break: keep-all;
}

.double-shell {
  padding: 1px;
  border-radius: 2rem;
  background:
    linear-gradient(135deg, rgba(255, 255, 255, 0.78), rgba(255, 255, 255, 0.32)),
    rgba(17, 24, 39, 0.05);
  box-shadow:
    0 30px 80px -42px rgba(43, 31, 18, 0.26),
    inset 0 1px 0 rgba(255, 255, 255, 0.68);
}

.double-core {
  border-radius: calc(2rem - 1px);
  background:
    linear-gradient(180deg, rgba(255, 255, 255, 0.92), rgba(253, 249, 243, 0.86));
  box-shadow: inset 0 1px 1px rgba(255, 255, 255, 0.55);
}

.search-shell {
  max-width: 44rem;
  margin-top: 2rem;
}

.search-box {
  display: flex;
  align-items: center;
  gap: 0.85rem;
  padding: 0.75rem;
}

.search-icon {
  margin-left: 0.65rem;
  color: var(--color-muted);
  flex-shrink: 0;
}

.search-input {
  flex: 1;
  min-width: 0;
  border: 0;
  background: transparent;
  color: var(--color-ink);
  font-size: 0.98rem;
  outline: none;
}

.search-input::placeholder {
  color: #9f9a90;
}

.search-btn,
.primary-cta,
.secondary-cta,
.panel-link,
.popular-tag,
.feed-card,
.nav-link,
.btn-ghost,
.btn-primary,
.icon-btn,
.user-menu {
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

.search-btn,
.primary-cta,
.secondary-cta {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  min-height: 3.5rem;
  padding: 0.95rem 1.15rem 0.95rem 1.5rem;
  border: 0;
  border-radius: 999px;
  cursor: pointer;
  font-size: 0.98rem;
  font-weight: 600;
  text-decoration: none;
  white-space: nowrap;
}

.search-btn,
.primary-cta {
  color: #fffaf5;
  background: linear-gradient(135deg, #2f2722, #7e5a41);
  box-shadow: 0 18px 40px -26px rgba(126, 90, 65, 0.85);
}

.secondary-cta {
  color: var(--color-ink);
  background: rgba(255, 255, 255, 0.64);
  border: 1px solid rgba(77, 61, 46, 0.12);
}

.search-btn:hover,
.primary-cta:hover,
.secondary-cta:hover,
.panel-link:hover,
.popular-tag:hover,
.feed-card:hover {
  transform: translateY(-2px) scale(1.01);
}

.search-btn:active,
.primary-cta:active,
.secondary-cta:active {
  transform: scale(0.98);
}

.btn-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 1.95rem;
  height: 1.95rem;
  border-radius: 999px;
  background: rgba(255, 250, 245, 0.16);
}

.popular-searches,
.hero-actions {
  display: flex;
  align-items: center;
  gap: 0.85rem;
  flex-wrap: wrap;
}

.popular-searches {
  margin-top: 1.2rem;
}

.popular-label {
  color: var(--color-muted);
  font-size: 0.9rem;
  font-weight: 500;
}

.popular-tag {
  padding: 0.72rem 1rem;
  border: 1px solid rgba(88, 70, 53, 0.08);
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.58);
  color: var(--color-ink);
  cursor: pointer;
  font-size: 0.9rem;
  font-weight: 500;
}

.hero-actions {
  margin-top: 1.6rem;
}

.hero-stack {
  display: grid;
  gap: 1rem;
}

.signal-core,
.metric-core,
.panel-core {
  padding: 1.35rem;
}

.signal-card {
  transform: translateY(1.25rem);
}

.signal-header,
.panel-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
}

.signal-label,
.panel-kicker {
  display: block;
  margin-bottom: 0.45rem;
  color: var(--color-muted);
  font-size: 0.8rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.signal-header h2,
.section-head h2 {
  font-family: var(--font-display);
  letter-spacing: -0.04em;
}

.signal-header h2 {
  font-size: 1.5rem;
  line-height: 1.12;
}

.signal-badge,
.mini-badge {
  display: inline-flex;
  align-items: center;
  padding: 0.42rem 0.78rem;
  border-radius: 999px;
  background: rgba(196, 142, 102, 0.14);
  color: var(--color-accent);
  font-size: 0.74rem;
  font-weight: 700;
  letter-spacing: 0.06em;
}

.signal-list,
.post-list,
.job-list,
.contest-list,
.brief-list {
  display: grid;
  gap: 0.95rem;
  margin-top: 1.15rem;
}

.signal-item {
  padding: 1rem 1.05rem;
  border-radius: 1.35rem;
  background: rgba(255, 255, 255, 0.68);
  border: 1px solid rgba(94, 76, 60, 0.08);
}

.signal-kicker {
  display: inline-block;
  margin-bottom: 0.45rem;
  color: var(--color-accent);
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.signal-item strong,
.feed-card h4,
.brief-item strong {
  display: block;
  color: var(--color-ink);
  font-size: 1rem;
  line-height: 1.45;
  word-break: keep-all;
}

.signal-item p,
.feed-card p,
.section-head p,
.brief-item p,
.metric-detail,
.detail-row,
.feed-footer,
.brand-row p {
  color: var(--color-muted);
  line-height: 1.7;
  word-break: keep-all;
}

.metric-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1rem;
}

.metric-card:nth-child(2) {
  transform: translateY(2.5rem);
}

.metric-card:nth-child(3) {
  transform: translateY(0.8rem);
}

.metric-core {
  min-height: 10.4rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.metric-label {
  color: var(--color-muted);
  font-size: 0.82rem;
  font-weight: 600;
  letter-spacing: 0.05em;
}

.metric-value {
  font-family: var(--font-display);
  font-size: clamp(2rem, 4vw, 2.8rem);
  font-weight: 700;
  letter-spacing: -0.06em;
  color: var(--color-ink);
  font-variant-numeric: tabular-nums;
}

.metric-detail {
  font-size: 0.92rem;
}

.dashboard-section {
  padding-top: 6rem;
}

.section-head {
  display: grid;
  grid-template-columns: minmax(0, 0.9fr) minmax(0, 1fr);
  gap: 1.5rem;
  align-items: end;
  margin-bottom: 1.5rem;
}

.section-head h2 {
  margin-top: 1rem;
  font-size: clamp(2rem, 4vw, 3.3rem);
  color: var(--color-ink);
  line-height: 1.02;
}

.section-head p {
  max-width: 36rem;
  font-size: 0.98rem;
}

.dashboard-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.2fr) minmax(0, 0.8fr);
  gap: 1rem;
  align-items: start;
}

.panel-posts {
  grid-row: span 2;
}

.panel-core {
  padding: 1.4rem;
}

.panel-header h3 {
  color: var(--color-ink);
  font-family: var(--font-display);
  font-size: 1.55rem;
  line-height: 1.06;
  letter-spacing: -0.04em;
}

.panel-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 2.75rem;
  padding: 0 1rem;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.7);
  border: 1px solid rgba(88, 70, 53, 0.1);
  color: var(--color-ink);
  font-size: 0.9rem;
  font-weight: 600;
  text-decoration: none;
  white-space: nowrap;
}

.feed-card {
  padding: 1rem;
  border-radius: 1.35rem;
  border: 1px solid rgba(90, 72, 55, 0.08);
  background: rgba(255, 255, 255, 0.65);
}

.feed-card:hover {
  border-color: rgba(126, 90, 65, 0.22);
  box-shadow: 0 18px 50px -32px rgba(94, 76, 60, 0.34);
}

.feed-meta,
.feed-footer,
.brand-row,
.detail-row,
.brand-head,
.post-author-wrap {
  display: flex;
  align-items: center;
}

.feed-meta,
.feed-footer,
.detail-row {
  justify-content: space-between;
  gap: 0.75rem;
}

.post-author-wrap,
.brand-row {
  gap: 0.85rem;
  align-items: flex-start;
}

.feed-meta strong,
.brand-head strong {
  color: var(--color-ink);
  font-size: 0.95rem;
}

.feed-meta span,
.feed-meta time,
.post-author-wrap span,
.detail-row span,
.feed-footer span {
  color: var(--color-muted);
  font-size: 0.85rem;
}

.feed-card h4,
.brand-row p {
  margin-top: 0.8rem;
}

.tag-row {
  display: flex;
  gap: 0.55rem;
  flex-wrap: wrap;
  margin-top: 0.9rem;
}

.chip {
  display: inline-flex;
  align-items: center;
  padding: 0.48rem 0.7rem;
  border-radius: 999px;
  background: rgba(196, 142, 102, 0.12);
  color: var(--color-accent);
  font-size: 0.8rem;
  font-weight: 600;
}

.chip-dark {
  background: rgba(49, 40, 33, 0.08);
  color: var(--color-ink);
}

.feed-footer,
.detail-row {
  margin-top: 0.95rem;
  flex-wrap: wrap;
}

.detail-row strong {
  color: var(--color-accent);
  font-size: 0.9rem;
  font-variant-numeric: tabular-nums;
}

.post-avatar,
.brand-logo {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  overflow: hidden;
}

.post-avatar {
  width: 2.75rem;
  height: 2.75rem;
  border-radius: 999px;
  color: #5d4a38;
  font-size: 0.95rem;
  font-weight: 700;
}

.brand-logo {
  width: 3rem;
  height: 3rem;
  border-radius: 0.9rem;
  background: rgba(255, 255, 255, 0.82);
  border: 1px solid rgba(88, 70, 53, 0.08);
}

.brand-logo img {
  width: 74%;
  height: 74%;
  object-fit: contain;
}

.logo-fallback {
  background: linear-gradient(135deg, rgba(196, 142, 102, 0.18), rgba(255, 255, 255, 0.8));
}

.brief-core {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.brief-item {
  padding: 1rem;
  border-radius: 1.35rem;
  background: rgba(255, 255, 255, 0.68);
  border: 1px solid rgba(90, 72, 55, 0.08);
}

.brief-item span {
  color: var(--color-accent);
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.brief-item strong {
  margin-top: 0.45rem;
}

.brief-item p {
  margin-top: 0.45rem;
  font-size: 0.92rem;
}

.brief-cta {
  margin-top: auto;
  padding: 1.2rem;
  border-radius: 1.5rem;
  background: linear-gradient(135deg, rgba(52, 43, 35, 0.96), rgba(106, 77, 58, 0.88));
  color: #fef8f2;
}

.brief-cta p {
  color: rgba(255, 248, 241, 0.78);
  line-height: 1.7;
}

.full-width {
  width: 100%;
  margin-top: 1rem;
}

.reveal {
  opacity: 0;
  transform: translateY(2rem);
  filter: blur(8px);
}

.reveal.is-visible {
  animation: fadeInUp 0.9s cubic-bezier(0.16, 1, 0.3, 1) forwards;
  animation-delay: calc(var(--index, 0) * 80ms);
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(2rem);
    filter: blur(8px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
    filter: blur(0);
  }
}

@media (max-width: 1024px) {
  .hero-grid,
  .dashboard-grid,
  .section-head {
    grid-template-columns: 1fr;
  }

  .signal-card,
  .metric-card:nth-child(2),
  .metric-card:nth-child(3) {
    transform: none;
  }

  .panel-posts {
    grid-row: auto;
  }
}

@media (max-width: 768px) {
  .hero-section {
    padding-top: 7rem;
  }

  .page-shell {
    width: min(100% - 24px, 1200px);
  }

  .hero-copy {
    padding-top: 0.5rem;
  }

  .hero-title {
    max-width: none;
    font-size: clamp(2.6rem, 14vw, 4rem);
  }

  .search-box {
    flex-wrap: wrap;
  }

  .search-input {
    width: 100%;
    min-height: 2.75rem;
  }

  .search-btn,
  .primary-cta,
  .secondary-cta {
    width: 100%;
  }

  .metric-grid {
    grid-template-columns: 1fr;
  }

  .signal-header,
  .panel-header,
  .feed-meta {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>
