<template>
  <div class="contest-container"> <header class="contest-header reveal" style="--index: 0">
      <p class="subtitle">CONTEST & CHALLENGE</p>
     <h1 class="title">🏆 공모전</h1>
      <h3>IT 공모전과 해커톤에 도전하세요!</h3>
   </header>

    <div class="filter-wrapper card reveal" style="--index: 1">
      <div class="filter-top-row">
        <div class="search-box">
          <input type="text" v-model="searchQuery" placeholder="공모전 명, 주최 기관, 분야 검색" class="search-input">
        </div>

        <div class="sort-options">
          <span :class="{ active: currentSort === 'popular' }" @click="currentSort = 'popular'">인기순</span>
          <span class="divider">|</span>
          <span :class="{ active: currentSort === 'latest' }" @click="currentSort = 'latest'">최신순</span>
          <span class="divider">|</span>
          <span :class="{ active: currentSort === 'prize' }" @click="currentSort = 'prize'">상금순</span>
        </div>
      </div>

      <div class="category-row">
        <button v-for="category in categories" :key="category" @click="selectedCategory = category"
          :class="['tag-btn', { active: selectedCategory === category }]">
          {{ category }}
        </button>
      </div>
    </div>

    <div class="contest-grid">
      <div v-for="(contest, index) in sortedContests" :key="contest.id" 
           class="contest-card card reveal" 
           :style="{ '--index': index + 2 }">
        
        <div class="card-body">
          <div class="card-top-status">
            <span class="d-day-tag" :class="{ 'urgent': contest.dDay <= 7 }">
              {{ contest.dDay === 0 ? '오늘 마감' : `D-${contest.dDay}` }}
            </span>
            <span class="view-count">조회 {{ contest.views.toLocaleString() }}</span>
          </div>

          <div class="main-info-section">
            <div class="company-row">
              <p class="company-name-large">{{ contest.organizer }}</p>
              <div class="company-logo-small" :style="{ backgroundColor: contest.themeColor }">
                <span class="logo-text-small">{{ contest.logoText }}</span>
              </div>
            </div>
            
            <h3 class="contest-title">{{ contest.title }}</h3>

            <div class="skills-tags">
              <span v-for="tag in contest.tags" :key="tag" class="skill-badge">
                #{{ tag }}
              </span>
            </div>
          </div>

          <div class="card-footer">
            <div class="footer-item">
              <span class="label">총 시상금</span>
              <span class="value salary">{{ contest.prize }}</span>
            </div>
            <div class="footer-item">
              <span class="label">참가대상</span>
              <span class="value">{{ contest.target }}</span>
            </div>
            <div class="footer-item">
              <span class="label">혜택</span>
              <span class="value">{{ contest.benefit }}</span>
            </div>
          </div>
        </div>

        <div class="card-action">
          <button class="apply-btn">공모전 상세정보</button>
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
      categories: ['전체','기획', '아이디어', '디자인', '개발/SW', '논문/학술'], // 페이지 성격에 맞게 수정
      currentSort: 'popular',
      contests: [
        { id: 1, organizer: 'Goodle', title: '2025 AI/ML 챌린지', dDay: 7, target: '일반인/학생', prize: '총 5,000만', benefit: '인턴십 기회', views: 1234, date: '2026-04-10', themeColor: '#FEE500', logoText: 'G', tags: ['AI/ML', '딥러닝','Python'] },
        { id: 2, organizer: '네이버', title: '웹서비스 개발 공모전', dDay: 5, target: '일반인/학생', prize: '총 3,000만', benefit: '입사 지원권', views: 892, date: '2026-04-15', themeColor: '#03C75A', logoText: 'N', tags: ['웹개발', 'React', 'Node.js'] },
        { id: 3, organizer: '삼성전자', title: '제 8회 삼성 보안 기술 포럼', dDay: 15, target: '대학(원)생', prize: '총 5,000만', benefit: '채용 가산점', views: 520, date: '2026-04-17', themeColor: '#0747AD', logoText: 'S', tags: ['보안', '해킹', '논문'] },
        { id: 4, organizer: '과학기술정보통신부', title: '공공데이터 활용 창업경진대회', dDay: 3, target: '전국민', prize: '총 1억', benefit: '창업 지원', views: 410, date: '2026-04-16', themeColor: '#1e3a8a', logoText: 'G', tags: ['창업', '공공데이터', '기획'] },
        { id: 5, organizer: '카카오', title: 'Kakao Arena: 쇼핑 추천 시스템', dDay: 20, target: '일반인/학생', prize: '총 2,000만', benefit: '인턴십 기회', views: 730, date: '2026-04-10', themeColor: '#FEE500', logoText: 'K', tags: ['추천시스템', '데이터분석'] },
        
      ]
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
    sortedContests() {
      let list = [...this.contests];

      
      
      // 검색 필터링
      if (this.searchQuery) {
        const q = this.searchQuery.toLowerCase();
        list = list.filter(c => 
          c.title.toLowerCase().includes(q) || 
          c.organizer.toLowerCase().includes(q) ||
          c.tags.some(tag => tag.toLowerCase().includes(q))
        );
      }
      
      // 정렬 로직
      if (this.currentSort === 'popular') return list.sort((a, b) => b.views - a.views);
      if (this.currentSort === 'latest') return list.sort((a, b) => new Date(b.date) - new Date(a.date));
      if (this.currentSort === 'prize') return list.sort((a, b) => b.benefit - a.benefit);
      
      return list;
    }
  },
  mounted() {
    this.$nextTick(() => {
      setTimeout(() => {
        this.initReveal();
      }, 100);
    });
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
      const observer = new IntersectionObserver(observerCallback, { threshold: 0.01 });
      const reveals = document.querySelectorAll(".reveal");
      if (reveals.length === 0) {
        setTimeout(() => this.initReveal(), 100);
        return;
      }
      reveals.forEach((el) => observer.observe(el));
    }
  }
}
</script>

<style scoped>
/* contestListView.vue와 동일한 스타일 가이드 사용 */
.contest-container { max-width: 1440px; margin: 0 auto; padding: 60px 40px; background-color: transparent; font-family: 'Pretendard', sans-serif; }
.contest-header { margin-bottom: 50px; }
.title { font-size: 34px; font-weight: 800; color: #1a1a1a; line-height: 1.3; }
.subtitle { color: #a68b6a; font-weight: 700; margin-bottom: 10px; }

/* 필터 전체를 감싸는 영역 */
.filter-wrapper {
  display: flex;
  flex-direction: column; /* 전체를 위(검색/정렬) 아래(카테고리)로 배치 */
  gap: 20px;
  padding: 25px;
  background: white;
  border-radius: 15px;
  margin-bottom : 20px;
}

/* 검색창과 정렬 옵션을 양 끝으로 정렬 */
.filter-top-row {
  display: flex;
  justify-content: space-between; /* 검색창은 왼쪽, 정렬은 오른쪽 */
  align-items: center; /* 세로 높이 중앙 맞춤 */
  width: 100%;
  gap: 20px;
}

/* 정렬 옵션 스타일 */
.sort-options {
  white-space: nowrap; /* 줄바꿈 방지 */
  font-size: 14px;
}

/* 2단: 카테고리 행 */
.category-row {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  justify-content: flex-start; /* 왼쪽 정렬 */
}

/* 3. 검색창 너비 조정 (정렬 옵션 공간 확보) */
/* 검색창 너비 확보 */
.search-box {
  flex: 1; 
  max-width: 500px;
}

.search-input {
  border: none;
  background: #f2f0ed;
  padding: 12px 20px;
  border-radius: 12px;
  width: 500px;
  outline: none;
}
.sort-options span { cursor: pointer; margin: 0 10px; transition: 0.3s; }
.sort-options span.active { color: #5d4037; font-weight: 700; }
.sort-options span { cursor: pointer; margin: 0 10px; transition: 0.3s; }
.sort-options span.active { color: #5d4037; font-weight: 700; }

.contest-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 25px; }
.card { background: white; border-radius: 28px; box-shadow: 0 10px 40px rgba(0,0,0,0.03); transition: transform 0.3s ease; }
.contest-card:hover { transform: translateY(-8px); }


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

.card-body { padding: 35px; }
.card-top-status { display: flex; justify-content: flex-end; align-items: center; gap: 12px; margin-bottom: 15px; }
.d-day-tag { background: #f0e6db; color: #8d6e63; padding: 3px 10px; border-radius: 6px; font-size: 11px; font-weight: 800; }
.d-day-tag.urgent { background: #ffebee; color: #e53935; }
.view-count { font-size: 12px; color: #ccc; }

.main-info-section { display: flex; flex-direction: column; margin-bottom: 25px; }
.company-row { display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }
.company-name-large { font-size: 26px; font-weight: 800; color: #1a1a1a; letter-spacing: -0.5px; }
.company-logo-small { width: 32px; height: 32px; border-radius: 8px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.logo-text-small { color: white; font-size: 16px; font-weight: 800; }

.contest-title { font-size: 19px; font-weight: 700; color: #5d4037; line-height: 1.2; margin-bottom: 12px; }
.skills-tags { display: flex; flex-wrap: wrap; gap: 6px; }
.skill-badge { font-size: 12px; color: #a68b6a; font-weight: 600; background: #fdfaf7; padding: 2px 8px; border-radius: 4px; }

.card-footer { display: flex; gap: 30px; padding-top: 20px; border-top: 1px solid #f5f5f5; }
.footer-item { display: flex; flex-direction: column; }
.label { font-size: 11px; color: #bbb; margin-bottom: 4px; }
.value { font-size: 14px; color: #555; font-weight: 600; }
.salary { color: #5d4037; }

.card-action { padding: 0 35px 35px 35px; }
.apply-btn { width: 100%; background: #f8f6f3; border: none; padding: 15px; border-radius: 18px; color: #5d4037; font-weight: 700; cursor: pointer; transition: 0.3s; }
.apply-btn:hover { background: #5d4037; color: white; }

/* Reveal 애니메이션 스타일 */
.reveal { 
  opacity: 0; 
  transform: translateY(2rem); 
  filter: blur(8px); 
  /* transition이 빠져있다면 추가해주는 것이 좋습니다 */
  transition: all 0.9s cubic-bezier(0.16, 1, 0.3, 1);
}

.reveal.is-visible { 
  opacity: 1; /* 핵심: 이게 실행되어야 보입니다 */
  transform: translateY(0); 
  filter: blur(0);
}
@keyframes fadeInUp { from { opacity: 0; transform: translateY(2rem); filter: blur(8px); } to { opacity: 1; transform: translateY(0); filter: blur(0); } }

@media (max-width: 900px) { .contest-grid { grid-template-columns: 1fr; } }
</style>