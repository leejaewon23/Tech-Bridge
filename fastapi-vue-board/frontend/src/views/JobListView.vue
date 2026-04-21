<template>
  <div class="job-container">
    <header class="job-header reveal">
      <p class="subtitle">CAREER OPPORTUNITIES</p>
      <h1 class="title">💼 채용 공고</h1>
      <h3>IT 기업의 최신 기업 정보를 확인하세요.</h3>
    </header>

    <div class="filter-wrapper card reveal">
      <div class="filter-top-row">
        <div class="search-box">
          <i class="fas fa-search search-icon"></i>
          <input type="text" v-model="searchQuery" placeholder="공모전 명, 주최 기관 검색" class="search-input">
        </div>

        <div class="sort-options">
          <span :class="{ active: currentSort === 'views' }" @click="currentSort = 'views'">인기순</span>
          <span class="divider">|</span>
          <span :class="{ active: currentSort === 'latest' }" @click="currentSort = 'latest'">최신순</span>
          <span class="divider">|</span>
          <span :class="{ active: currentSort === 'remaining' }" @click="currentSort = 'remaining'">남은 기간순</span>
        </div>
      </div>

      <div class="category-row">
        <button v-for="category in categories" :key="category" @click="selectedCategory = category"
          :class="['tag-btn', { active: selectedCategory === category }]">
          {{ category }}
        </button>
      </div>
    </div>
    <div class="job-grid">
      <div v-for="(job, index) in sortedJobs" :key="job.id" class="job-card card reveal" :style="{ '--index': index }">

        <div class="card-body">
          <div class="card-top-status">
            <span class="d-day-tag" :class="{ 'urgent': job.dDay <= 3 }">
              {{ job.dDay === 0 ? '오늘 마감' : `D-${job.dDay}` }}
            </span>
            <span class="view-count">조회 {{ job.views.toLocaleString() }}</span>
          </div>

          <div class="main-info-section">
            <div class="company-row">
              <p class="company-name-large">{{ job.company }}</p>
              <div class="company-logo-small" :style="{ backgroundColor: job.themeColor }">
                <span class="logo-text-small">{{ job.logoText }}</span>
              </div>
            </div>

            <div class="title-with-logo">
              <h3 class="job-title">{{ job.title }}</h3>
            </div>

            <div class="skills-tags">
              <span v-for="skill in job.skills" :key="skill" class="skill-badge">
                #{{ skill }}
              </span>
            </div>
          </div>

          <div class="card-footer">
            <div class="footer-item">
              <span class="label">연봉</span>
              <span class="value salary">{{ job.salary }}</span>
            </div>
            <div class="footer-item">
              <span class="label">경력</span>
              <span class="value">{{ job.experience }}</span>
            </div>
            <div class="footer-item">
              <span class="label">지역</span>
              <span class="value">{{ job.location }}</span>
            </div>
          </div>
        </div>

        <div class="card-action">
          <button class="apply-btn">공고 상세보기</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      searchQuery: '',
      categories: ['전체', '신입', '경력', '인턴', '정규직', '계약직', '프리랜서'],
      currentSort: 'views',
      jobs: [
        { id: 1, company: '토스', title: 'iOS 앱 개발자', dDay: 5, location: '서울 강남', experience: '3년↑', salary: '6,500만~7,000만', views: 8100, date: '2026-04-17', themeColor: '#0050FF', logoText: 'T', skills: ['Swift', 'Combine'] },
        { id: 2, company: '넷플릭스', title: 'Senior UI Engineer', dDay: 2, location: '서울 중구', experience: '7년↑', salary: '1.2억↑', views: 8900, date: '2026-04-15', themeColor: '#E50914', logoText: 'N', skills: ['Node.js', 'React', 'AWS'] },
        { id: 3, company: '쿠팡', title: '검색 엔진 개발자', dDay: 14, location: '서울 송파', experience: '5년↑', salary: '1억↑', views: 8800, date: '2026-04-16', themeColor: '#E1251B', logoText: 'C', skills: ['Java', 'Elasticsearch', 'Python'] },
        { id: 4, company: '현대자동차', title: '자율주행 SW 개발', dDay: 7, location: '의왕', experience: '신입/경력', salary: '3,500만~4,500만', views: 7600, date: '2026-04-14', themeColor: '#002C5F', logoText: 'H', skills: ['C++', 'Python', 'Linux'] },
        { id: 5, company: 'SK하이닉스', title: 'AI 데이터 분석가', dDay: 3, location: '판교', experience: '2년↑', salary: '6,000만~8,000만', views: 6400, date: '2026-04-13', themeColor: '#F25022', logoText: 'S', skills: ['PyTorch', 'SQL', 'Hadoop'] },
        { id: 6, company: '네이버', title: '백엔드 개발자', dDay: 4, location: '성남 분당', experience: '3년↑', salary: '5,000만~7,000만', views: 12500, date: '2026-04-07', themeColor: '#03C75A', logoText: 'N', skills: ['Java', 'Spring', 'MySQL'] },
        { id: 7, company: '카카오', title: '프론트엔드 개발자', dDay: 1, location: '판교', experience: '2년↑', salary: '6,000만~9,000만', views: 9200, date: '2026-04-11', themeColor: '#FEE500', logoText: 'K', skills: ['React', 'TypeScript', 'Next.js'] },
        { id: 8, company: '삼성전자', title: '반도체 공정 자동화', dDay: 0, location: '수원', experience: '신입', salary: '3,000만~4,000만', views: 9500, date: '2026-04-08', themeColor: '#0747AD', logoText: 'S', skills: ['C#', '.NET', 'PLC'] }
      ]
    }
  },
  // 💡 스크롤 감지 로직 추가
  mounted() {
    this.initReveal();
  },
  methods: {
    initReveal() {
      const observerCallback = (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
          }
        });
      };

      const observer = new IntersectionObserver(observerCallback, {
        threshold: 0.1,
      });

      // reveal 클래스가 붙은 모든 요소를 감지
      document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));
    }
  },
  computed: {
    filteredItems() {
      let list = [...this.items];

      // 카테고리 필터링
      if (this.selectedCategory !== '전체') {
        list = list.filter(item => item.category === this.selectedCategory);
      }
      return list;
    },
    sortedJobs() {
      // 1. 원본 데이터 복사
      let list = Array.isArray(this.jobs) ? [...this.jobs] : [];

      // 2. 검색어 필터링
      if (this.searchQuery && this.searchQuery.trim() !== '') {
        const query = this.searchQuery.toLowerCase().trim();
        list = list.filter(job =>
          (job.company && job.company.toLowerCase().includes(query)) ||
          (job.title && job.title.toLowerCase().includes(query)) ||
          (job.position && job.position.toLowerCase().includes(query))
        );
      }

      // 3. 카테고리 필터링
      if (this.selectedCategory && this.selectedCategory !== '전체') {
        list = list.filter(job => {
          return job.job_category === this.selectedCategory || job.category === this.selectedCategory;
        });
      }

      // 4. 정렬 로직 (요청하신 부분)
      if (this.currentSort === 'views') {
        // 인기순: 조회수 높은 순 (내림차순)
        return list.sort((a, b) => (b.view_count || 0) - (a.view_count || 0));
      }

      else if (this.currentSort === 'latest') {
        // 최신순: date가 높을수록(최신일수록) 먼저 보임 (내림차순)
        return list.sort((a, b) => {
          const dateA = new Date(a.date || 0);
          const dateB = new Date(b.date || 0);
          return dateB - dateA;
        });
      }

      else if (this.currentSort === 'remaining') {
        // 남은 기간순: dDay 숫자가 작을수록 먼저 보임 (오름차순)
        return list.sort((a, b) => {
          // dDay가 없는 데이터는 맨 뒤로 보냄 (9999 설정)
          const dDayA = (a.dDay !== null && a.dDay !== undefined) ? a.dDay : 9999;
          const dDayB = (b.dDay !== null && b.dDay !== undefined) ? b.dDay : 9999;
          return dDayA - dDayB;
        });
      }

      else {
        // 기본값 및 'views' (인기순): 조회수 높은 순 (내림차순)
        return list.sort((a, b) => {
          // 문자열일 경우를 대비해 Number로 변환하여 정확히 비교
          const viewA = Number(a.view_count || 0);
          const viewB = Number(b.view_count || 0);
          return viewB - viewA;
        });
      }
    }
  }
}
</script>

<style scoped>
/* 보네주신 스타일 그대로 유지하고 .company-row만 추가 */
.job-container {
  max-width: 1440px;
  margin: 0 auto;
  padding: 60px 40px;
  background-color: transparent;
  font-family: 'Pretendard', sans-serif;
}

/* 1. 필터 컨테이너를 세로 정렬로 변경 */
.filter-wrapper {
  display: flex;
  flex-direction: column;
  /* 요소를 위아래로 배치 */
  gap: 20px;
  /* 검색창줄과 카테고리줄 사이 간격 */
  background: transparent;
  outline: none;
  padding: 25px;
  border-radius: 15px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
  margin-bottom: 20px;
}

/* 2. 검색창과 정렬 옵션을 가로로 배치 */
.filter-top-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
  gap: 20px;
}

/* 3. 검색창 너비 조정 (정렬 옵션 공간 확보) */
.search-input {
  border: none;
  background: #f2f0ed;
  padding: 12px 20px;
  border-radius: 12px;
  width: 500px;
  outline: none;
}

/* 5. 정렬 옵션 텍스트 줄바꿈 방지 */
.sort-options {
  white-space: nowrap;
  font-size: 14px;
  color: #bbb;
}

.sort-options span {
  cursor: pointer;
  margin: 0 10px;
  transition: 0.3s;
}

.sort-options span.active {
  color: #5d4037;
  font-weight: 700;
}

.subtitle {
  color: #a68b6a;
  font-weight: 700;
  margin-bottom: 10px;
}

.job-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 25px;
}

.card {
  background: white;
  border-radius: 28px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.03);
}

.card-body {
  padding: 40px 50px;
}

.card-top-status {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 12px;
  margin-bottom: 15px;
}

.d-day-tag {
  background: #f0e6db;
  color: #8d6e63;
  padding: 3px 10px;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 800;
}

.d-day-tag.urgent {
  background: #ffebee;
  color: #e53935;
}

.view-count {
  font-size: 12px;
  color: #ccc;
}

.main-info-section {
  display: flex;
  flex-direction: column;
  margin-bottom: 25px;
}

/* 💡 기업명 옆에 로고를 나란히 놓기 위한 설정 */
.company-row {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
}

.company-name-large {
  font-size: 26px;
  font-weight: 800;
  color: #1a1a1a;
  letter-spacing: -0.5px;
}

.title-with-logo {
  display: flex;
  align-items: center;
  margin-bottom: 12px;
}

.job-title {
  font-size: 19px;
  font-weight: 700;
  color: #5d4037;
  line-height: 1.2;
}

/* 4. 카테고리 버튼 정렬 */
.category-row {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  justify-content: flex-start;
  /* 왼쪽부터 정렬 */
}

.tag-btn {
  padding: 8px 18px;
  border-radius: 25px;
  border: 1px solid #eee;
  background: white;
  color: #888;
  font-size: 13px;
  cursor: pointer;
  transition: 0.2s;
}

.tag-btn.active {
  background: #5d4037;
  color: white;
  border-color: #5d4037;
}

.tag-btn:hover {
  background: #e5e0d8;
}

/* 로고 박스 크기와 스타일 유지 */
.company-logo-small {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.logo-text-small {
  color: white;
  font-size: 16px;
  font-weight: 800;
}

.skills-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.skill-badge {
  font-size: 12px;
  color: #a68b6a;
  font-weight: 600;
  background: #fdfaf7;
  padding: 2px 8px;
  border-radius: 4px;
}

.card-footer {
  display: flex;
  gap: 30px;
  padding-top: 20px;
  border-top: 1px solid #f5f5f5;
}

.footer-item {
  display: flex;
  flex-direction: column;
}

.label {
  font-size: 11px;
  color: #bbb;
  margin-bottom: 4px;
}

.value {
  font-size: 14px;
  color: #555;
  font-weight: 600;
}

.salary {
  color: #5d4037;
}

.card-action {
  padding: 0 35px 35px 35px;
}

.apply-btn {
  width: 100%;
  background: #f8f6f3;
  border: none;
  padding: 15px;
  border-radius: 18px;
  color: #5d4037;
  font-weight: 700;
  cursor: pointer;
  transition: 0.3s;
}

.apply-btn:hover {
  background: #5d4037;
  color: white;
}

/* 💡 애니메이션 기본 상태: 투명하고 아래로 2rem 내려가 있음 */
.reveal {
  opacity: 0;
  transform: translateY(2rem);
  filter: blur(8px);
  transition: all 0.9s cubic-bezier(0.16, 1, 0.3, 1);
}

/* 💡 HomeView.vue와 동일한 애니메이션 방식 적용 */
.reveal.is-visible {
  animation: fadeInUp 0.9s cubic-bezier(0.16, 1, 0.3, 1) forwards;
  animation-delay: calc(var(--index, 0) * 80ms);
  /* 순차적 등장 */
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

@media (max-width: 900px) {
  .job-grid {
    grid-template-columns: 1fr;
  }
}
</style>