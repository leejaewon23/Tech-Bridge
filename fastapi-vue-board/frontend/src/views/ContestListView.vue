<template>
  <div class="contest-container">
    <header class="contest-header reveal" style="--index: 0">
      <p class="subtitle">CONTEST & CHALLENGE</p>
      <h1 class="title">🏆 공모전</h1>
      <h3>IT 공모전과 해커톤에 도전하세요!</h3>
      <!-- 관리자 전용: 공모전 등록 버튼 -->
      <div v-if="isAdmin" class="admin-toolbar">
        <RouterLink to="/contests/create" class="admin-create-btn">
          + 공모전 등록
        </RouterLink>
      </div>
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
      <div v-for="(contest, index) in sortedContests" :key="contest.id" class="contest-card card card-hidden"
        :style="{ '--index': index + 2 }">

        <div class="card-body">
          <div class="card-top-status">
            <button class="scrap-btn" @click.stop="toggleScrap(contest.id, 'contest')"
              :class="{ scrapped: scrappedIds.includes(contest.id + '_contest') }">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" class="bookmark-icon">
                <path d="M5 3h14a1 1 0 0 1 1 1v17l-8-4-8 4V4a1 1 0 0 1 1-1z" />
              </svg>
            </button>
            <span class="d-day-tag" :class="{ 'urgent': calcDDay(contest.deadline) <= 7 }">
              {{ calcDDay(contest.deadline) === 0 ? '오늘 마감' : calcDDay(contest.deadline) > 0 ? `D-${calcDDay(contest.deadline)}` : `D-${contest.dDay || '?'}` }}
            </span>
            <span class="view-count">조회 {{ (contest.views || 0).toLocaleString() }}</span>
          </div>

          <div class="main-info-section">
            <div class="company-row">
              <p class="company-name-large">{{ contest.organizer }}</p>
              <div class="company-logo-small" :style="{ backgroundColor: contest.themeColor || '#8d6e63' }">
                <span class="logo-text-small">{{ (contest.organizer || 'C').charAt(0) }}</span>
              </div>
            </div>

            <h3 class="contest-title">{{ contest.title }}</h3>

            <div class="skills-tags">
              <span v-for="tag in (contest.tags || [])" :key="tag" class="skill-badge">
                #{{ tag }}
              </span>
              <span v-if="contest.category" class="skill-badge">#{{ contest.category }}</span>
            </div>
          </div>

          <div class="card-footer">
            <div class="footer-item">
              <span class="label">총 시상금</span>
              <span class="value salary">{{ contest.prize || '-' }}</span>
            </div>
            <div class="footer-item">
              <span class="label">참가대상</span>
              <span class="value">{{ contest.target || '-' }}</span>
            </div>
          </div>
        </div>

        <div class="card-action">
          <a v-if="contest.external_url" :href="contest.external_url" target="_blank" class="apply-btn">
            공모전 상세정보
          </a>
          <button v-else class="apply-btn">공모전 상세정보</button>

          <!-- 관리자 전용 버튼 -->
          <div v-if="isAdmin" class="admin-card-actions">
            <RouterLink :to="`/contests/${contest.id}/edit`" class="admin-edit-btn">수정</RouterLink>
            <button class="admin-delete-btn" @click="deleteContest(contest.id, contest.title)">삭제</button>
          </div>
        </div>
      </div>
    </div>

    <!-- 데이터 없을 때 -->
    <div v-if="sortedContests.length === 0 && !loading" class="empty-state">
      <p>공모전이 없습니다.</p>
      <RouterLink v-if="isAdmin" to="/contests/create" class="admin-create-btn">+ 첫 공모전 등록하기</RouterLink>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { mapState } from 'pinia';
import { useAuthStore } from '@/stores/auth';

export default {
  computed: {
    ...mapState(useAuthStore, ['isAdmin']),
    filteredContests() {
      if (!this.contests || !Array.isArray(this.contests)) return [];
      let list = [...this.contests];
      if (this.selectedCategory !== '전체') {
        list = list.filter(item => item.category === this.selectedCategory);
      }
      if (this.searchQuery) {
        const q = this.searchQuery.toLowerCase();
        list = list.filter(c =>
          (c.title && c.title.toLowerCase().includes(q)) ||
          (c.organizer && c.organizer.toLowerCase().includes(q)) ||
          (c.tags && c.tags.some(tag => tag.toLowerCase().includes(q)))
        );
      }
      return list;
    },
    sortedContests() {
      let list = [...this.filteredContests];
      if (this.currentSort === 'popular') {
        list.sort((a, b) => (b.views || 0) - (a.views || 0));
      } else if (this.currentSort === 'latest') {
        list.sort((a, b) => new Date(b.created_at || b.date || 0) - new Date(a.created_at || a.date || 0));
      } else if (this.currentSort === 'prize') {
        const getPrize = (str) => {
          if (!str) return 0;
          const num = parseInt(str.toString().replace(/[^0-9]/g, ''));
          return isNaN(num) ? 0 : num;
        };
        list.sort((a, b) => getPrize(b.prize) - getPrize(a.prize));
      }
      return list;
    }
  },
  data() {
    return {
      scrappedIds: [],
      currentUserId: null,
      searchQuery: '',
      selectedCategory: '전체',
      categories: ['전체', '기획', '아이디어', '디자인', '개발/SW', '논문/학술'],
      currentSort: 'popular',
      loading: false,
      contests: [],
    }
  },
  mounted() {
    this.$nextTick(() => {
      setTimeout(async () => {
        try {
          this.initReveal();
          await Promise.allSettled([
            this.fetchContests(),
            this.fetchCurrentUser(),
            this.fetchMyScraps()
          ]);
        } catch (error) {
          console.error("초기화 중 오류 발생:", error);
        }
      }, 200);
    });
  },
  methods: {
    calcDDay(deadline) {
      if (!deadline) return 999;
      const diff = new Date(deadline) - new Date();
      return Math.ceil(diff / (1000 * 60 * 60 * 24));
    },
    initReveal() {
      const observerCallback = (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) entry.target.classList.add("is-visible");
        });
      };
      const observer = new IntersectionObserver(observerCallback, { threshold: 0.1 });
      const targets = document.querySelectorAll(".reveal, .card-hidden");
      if (targets.length === 0) {
        setTimeout(() => this.initReveal(), 200);
        return;
      }
      targets.forEach((el) => observer.observe(el));
    },
    async fetchContests() {
      this.loading = true;
      try {
        const res = await axios.get('http://localhost:8000/contests/?limit=50');
        this.contests = res.data;
      } catch (e) {
        console.error("공모전 로드 실패:", e);
      } finally {
        this.loading = false;
      }
    },
    async fetchCurrentUser() {
      const token = localStorage.getItem('access_token');
      if (!token) return;
      try {
        const res = await axios.get('http://localhost:8000/auth/me', {
          headers: { Authorization: `Bearer ${token}` }
        });
        this.currentUserId = res.data.id;
      } catch (e) { console.error("사용자 정보 로드 실패"); }
    },
    async fetchMyScraps() {
      const token = localStorage.getItem('access_token');
      if (!token) return;
      try {
        const res = await axios.get('http://localhost:8000/scraps/', {
          headers: { Authorization: `Bearer ${token}` }
        });
        if (res.data && Array.isArray(res.data)) {
          this.scrappedIds = res.data.map(s =>
            s.job_id ? s.job_id + '_job' : s.contest_id + '_contest'
          );
        }
      } catch (e) { this.scrappedIds = []; }
    },
    async toggleScrap(targetId, type) {
      const token = localStorage.getItem('access_token');
      if (!token) {
        alert('로그인 후 이용할 수 있습니다.');
        return;
      }
      const key = `${targetId}_${type}`;
      const isScrapped = this.scrappedIds.includes(key);
      try {
        if (isScrapped) {
          const res = await axios.get('http://localhost:8000/scraps/', {
            headers: { Authorization: `Bearer ${token}` }
          });
          if (res.data && Array.isArray(res.data)) {
            const scrap = res.data.find(s => s.contest_id === targetId);
            if (scrap) {
              await axios.delete(`http://localhost:8000/scraps/${scrap.id}`, {
                headers: { Authorization: `Bearer ${token}` }
              });
              this.scrappedIds = this.scrappedIds.filter(id => id !== key);
            }
          }
        } else {
          await axios.post('http://localhost:8000/scraps/',
            { scrap_type: type, target_id: targetId },
            { headers: { Authorization: `Bearer ${token}` } }
          );
          this.scrappedIds = [...this.scrappedIds, key];
        }
      } catch (e) {
        console.error("스크랩 처리 중 에러:", e);
      }
    },
    async deleteContest(contestId, contestTitle) {
      if (!confirm(`"${contestTitle}" 공모전을 삭제하시겠습니까?`)) return;
      const token = localStorage.getItem('access_token');
      try {
        await axios.delete(`http://localhost:8000/contests/${contestId}`, {
          headers: { Authorization: `Bearer ${token}` }
        });
        this.contests = this.contests.filter(c => c.id !== contestId);
        alert('공모전이 삭제되었습니다.');
      } catch (e) {
        alert(e.response?.data?.detail || '삭제에 실패했습니다.');
      }
    }
  }
}
</script>

<style scoped>
.contest-container {
  max-width: 1440px;
  margin: 0 auto;
  padding: 60px 40px;
  font-family: 'Pretendard', sans-serif;
}

/* 관리자 툴바 */
.admin-toolbar { margin-top: 20px; }

.admin-create-btn {
  display: inline-block;
  padding: 12px 24px;
  background: #5d4037;
  color: white;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 700;
  text-decoration: none;
  transition: background 0.2s;
}

.admin-create-btn:hover { background: #3e2723; }

/* 관리자 카드 버튼 */
.admin-card-actions {
  display: flex;
  gap: 8px;
  margin-top: 10px;
}

.admin-edit-btn {
  flex: 1;
  padding: 10px;
  background: #fff8f0;
  color: #e65100;
  border: 1px solid #ffcc80;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 700;
  text-align: center;
  text-decoration: none;
  transition: all 0.2s;
}

.admin-edit-btn:hover { background: #ffe0b2; }

.admin-delete-btn {
  flex: 1;
  padding: 10px;
  background: #fff5f5;
  color: #c62828;
  border: 1px solid #ffcdd2;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s;
}

.admin-delete-btn:hover { background: #ffcdd2; }

.empty-state {
  text-align: center;
  padding: 80px 20px;
  color: #aaa;
  font-size: 16px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
}

/* 기존 스타일 */
.title { font-size: 34px; font-weight: 800; color: #1a1a1a; margin-bottom: 5px; }
.subtitle { color: #a68b6a; font-weight: 700; margin-bottom: 10px; }

.filter-wrapper {
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding: 25px;
  background: white;
  border-radius: 15px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
  margin-bottom: 20px;
}

.filter-top-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
  gap: 20px;
}

.search-input {
  border: none;
  background: #f2f0ed;
  padding: 12px 20px;
  border-radius: 12px;
  width: 400px;
  outline: none;
}

.sort-options { white-space: nowrap; font-size: 14px; color: #bbb; }
.sort-options span { cursor: pointer; margin: 0 10px; }
.sort-options span.active { color: #5d4037; font-weight: 700; }

.contest-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 25px; }

.card {
  background: white;
  border-radius: 28px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.03);
  transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
  cursor: pointer;
}

.card:hover {
  transform: translateY(-8px) scale(1.03);
  box-shadow: 0 15px 30px rgba(0, 0, 0, 0.12);
  border-color: #5d4037;
}

.category-row { display: flex; flex-wrap: wrap; gap: 8px; }

.tag-btn {
  padding: 8px 18px;
  border-radius: 25px;
  border: 1px solid #eee;
  background: white;
  color: #888;
  font-size: 13px;
  cursor: pointer;
}

.tag-btn.active { background: #5d4037; color: white; border-color: #5d4037; }

.card-body { padding: 35px; }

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

.d-day-tag.urgent { background: #ffebee; color: #e53935; }
.view-count { font-size: 12px; color: #ccc; }

.company-row { display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }
.company-name-large { font-size: 26px; font-weight: 800; color: #1a1a1a; }

.company-logo-small {
  width: 32px; height: 32px;
  border-radius: 8px;
  display: flex; align-items: center; justify-content: center;
}

.logo-text-small { color: white; font-size: 16px; font-weight: 800; }
.contest-title { font-size: 19px; font-weight: 700; color: #5d4037; margin-bottom: 12px; }

.skill-badge {
  font-size: 12px; color: #a68b6a;
  background: #fdfaf7; padding: 2px 8px;
  border-radius: 4px; margin-right: 5px;
}

.card-footer {
  display: flex; gap: 30px;
  padding-top: 20px;
  border-top: 1px solid #f5f5f5;
  margin-top: 20px;
}

.footer-item { display: flex; flex-direction: column; }
.label { font-size: 11px; color: #bbb; }
.value { font-size: 14px; color: #555; font-weight: 600; }
.salary { color: #5d4037; }

.card-action { padding: 0 35px 35px 35px; }

.apply-btn {
  display: block;
  width: 100%;
  background: #f8f6f3;
  border: none;
  padding: 15px;
  border-radius: 18px;
  color: #5d4037;
  font-weight: 700;
  cursor: pointer;
  text-align: center;
  text-decoration: none;
  font-size: 15px;
  box-sizing: border-box;
}

.apply-btn:hover { background: #5d4037; color: white; }

.scrap-btn {
  background: none; border: none; outline: none;
  cursor: pointer; padding: 0;
  display: flex; align-items: center; justify-content: center;
  transition: transform 0.2s ease;
  margin-right: auto;
}

.scrap-btn:hover { transform: scale(1.1); }

.bookmark-icon {
  width: 24px; height: 24px;
  fill: none; stroke: #ccc; stroke-width: 2;
  transition: all 0.3s ease;
}

.scrapped .bookmark-icon { fill: #5d4037; stroke: #5d4037; }
.scrap-btn:hover .bookmark-icon { stroke: #5d4037; }

.reveal {
  opacity: 0; transform: translateY(2rem);
  filter: blur(8px);
  transition: all 0.9s cubic-bezier(0.16, 1, 0.3, 1);
}

.reveal.is-visible { opacity: 1; transform: translateY(0); filter: blur(0); }

.card-hidden {
  opacity: 0; transform: translateY(2rem); filter: blur(8px);
  transition: opacity 0.9s cubic-bezier(0.16, 1, 0.3, 1),
    filter 0.9s cubic-bezier(0.16, 1, 0.3, 1),
    transform 0.9s cubic-bezier(0.16, 1, 0.3, 1),
    box-shadow 0.3s ease, border-color 0.3s ease;
}

.card-hidden.is-visible { opacity: 1; transform: translateY(0); filter: blur(0); }
.card-hidden.is-visible:hover {
  transform: translateY(-8px) scale(1.03);
  box-shadow: 0 15px 30px rgba(0, 0, 0, 0.12);
  border-color: #5d4037;
}

@media (max-width: 900px) {
  .contest-grid { grid-template-columns: 1fr; }
}
</style>