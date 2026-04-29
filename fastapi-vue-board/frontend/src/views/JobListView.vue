<template>
  <div class="job-container">
    <header class="job-header reveal" style="--index: 0">
      <p class="subtitle">CAREER OPPORTUNITIES</p>
      <h1 class="title">💼 채용 공고</h1>
      <h3>IT 기업의 최신 기업 정보를 확인하세요.</h3>
      <!-- 관리자 전용: 채용공고 등록 버튼 -->
      <div v-if="isAdmin" class="admin-toolbar">
        <RouterLink to="/jobs/create" class="admin-create-btn">
          + 채용공고 등록
        </RouterLink>
      </div>
    </header>

    <div class="filter-wrapper card reveal" style="--index: 1">
      <div class="filter-top-row">
        <div class="search-box">
          <i class="fas fa-search search-icon"></i>
          <input type="text" v-model="searchQuery" placeholder="공고 명, 회사명 검색" class="search-input">
        </div>

        <div class="sort-options">
          <span :class="{ active: currentSort === 'views' }" @click="currentSort = 'views'">인기순</span>
          <span class="divider">|</span>
          <span :class="{ active: currentSort === 'latest' }" @click="currentSort = 'latest'">최신순</span>
          <span class="divider">|</span>
          <span :class="{ active: currentSort === 'remaining' }" @click="currentSort = 'remaining'">마감순</span>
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
      <div v-for="(job, index) in sortedJobs" :key="job.id" class="job-card card"
        :style="{ '--index': index + 2 }">
        <div class="card-body">
          <div class="card-top-status">
            <button class="scrap-btn" @click.stop="toggleScrap(job.id, 'job')"
              :class="{ scrapped: scrappedIds.includes(job.id + '_job') }">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" class="bookmark-icon">
                <path d="M5 3h14a1 1 0 0 1 1 1v17l-8-4-8 4V4a1 1 0 0 1 1-1z" />
              </svg>
            </button>
            <span class="d-day-tag" :class="{ 'urgent': calcDDay(job.deadline) <= 3 }">
              {{ calcDDay(job.deadline) === 0 ? '오늘 마감' : calcDDay(job.deadline) > 0 ? `D-${calcDDay(job.deadline)}` : (job.dDay === 0 ? '오늘 마감' : `D-${job.dDay || '?'}`) }}
            </span>
            <span class="view-count">조회 {{ (job.views || 0).toLocaleString() }}</span>
          </div>

          <div class="main-info-section">
            <div class="company-row">
              <p class="company-name-large">{{ job.company }}</p>
              <div class="company-logo-small" :style="{ backgroundColor: job.themeColor || '#8d6e63' }">
                <span class="logo-text-small">{{ (job.company || 'C').charAt(0) }}</span>
              </div>
            </div>

            <div class="title-with-logo">
              <h3 class="job-title">{{ job.title }}</h3>
            </div>

            <div class="skills-tags">
              <span v-for="skill in (job.skills || [])" :key="skill" class="skill-badge">
                #{{ skill }}
              </span>
              <span v-if="job.job_category" class="skill-badge">#{{ job.job_category }}</span>
            </div>
          </div>

          <div class="card-footer">
            <div class="footer-item">
              <span class="label">경력</span>
              <span class="value">{{ job.experience || '-' }}</span>
            </div>
            <div class="footer-item">
              <span class="label">지역</span>
              <span class="value">{{ job.region || job.location || '-' }}</span>
            </div>
            <div class="footer-item" v-if="job.education">
              <span class="label">학력</span>
              <span class="value">{{ job.education }}</span>
            </div>
          </div>
        </div>

        <div class="card-action">
          <a v-if="job.external_url" :href="job.external_url" target="_blank" class="apply-btn">
            공고 상세보기
          </a>
          <button v-else class="apply-btn">공고 상세보기</button>

          <!-- 관리자 전용 버튼 -->
          <div v-if="isAdmin" class="admin-card-actions">
            <RouterLink :to="`/jobs/${job.id}/edit`" class="admin-edit-btn">수정</RouterLink>
            <button class="admin-delete-btn" @click="deleteJob(job.id, job.title)">삭제</button>
          </div>
        </div>
      </div>
    </div>

    <!-- 데이터 없을 때 -->
    <div v-if="sortedJobs.length === 0 && !loading" class="empty-state">
      <p>채용공고가 없습니다.</p>
      <RouterLink v-if="isAdmin" to="/jobs/create" class="admin-create-btn">+ 첫 채용공고 등록하기</RouterLink>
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
    filteredJobs() {
      if (!this.jobs || !Array.isArray(this.jobs)) return [];
      const query = this.searchQuery ? this.searchQuery.toLowerCase().trim() : '';
      const category = this.selectedCategory;
      return this.jobs.filter(job => {
        const matchCategory = (category === '전체') || (job.category === category) || (job.job_category === category);
        const matchQuery = !query ||
          (job.title && job.title.toLowerCase().includes(query)) ||
          (job.company && job.company.toLowerCase().includes(query));
        return matchCategory && matchQuery;
      });
    },
    sortedJobs() {
      const list = [...this.filteredJobs];
      if (this.currentSort === 'views') return list.sort((a, b) => (b.views || 0) - (a.views || 0));
      if (this.currentSort === 'latest') return list.sort((a, b) => new Date(b.created_at || b.date || 0) - new Date(a.created_at || a.date || 0));
      if (this.currentSort === 'remaining') return list.sort((a, b) => this.calcDDay(a.deadline) - this.calcDDay(b.deadline));
      return list;
    }
  },
  data() {
    return {
      searchQuery: '',
      selectedCategory: '전체',
      categories: ['전체', '신입', '경력', '인턴', '정규직', '계약직', '프리랜서'],
      currentSort: 'latest',
      scrappedIds: [],
      currentUserId: null,
      loading: false,
      jobs: [],
    }
  },
  mounted() {
    this.$nextTick(() => {
      setTimeout(async () => {
        try {
          this.initReveal();
          await Promise.allSettled([
            this.fetchJobs(),
            this.fetchCurrentUser(),
            this.fetchMyScraps()
          ]);
        } catch (e) {
          console.error("Initialization error:", e);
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
      const reveals = document.querySelectorAll(".reveal");
      if (reveals.length === 0) {
        setTimeout(() => this.initReveal(), 200);
        return;
      }
      reveals.forEach((el) => observer.observe(el));
    },
    async fetchJobs() {
      this.loading = true;
      try {
        const res = await axios.get('http://localhost:8000/jobs/?limit=50');
        this.jobs = res.data;
      } catch (e) {
        console.error("채용공고 로드 실패:", e);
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
      } catch (e) { console.error("User fetch failed", e); }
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
            const scrap = res.data.find(s => s.job_id === targetId);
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
    async deleteJob(jobId, jobTitle) {
      if (!confirm(`"${jobTitle}" 채용공고를 삭제하시겠습니까?`)) return;
      const token = localStorage.getItem('access_token');
      try {
        await axios.delete(`http://localhost:8000/jobs/${jobId}`, {
          headers: { Authorization: `Bearer ${token}` }
        });
        this.jobs = this.jobs.filter(j => j.id !== jobId);
        alert('채용공고가 삭제되었습니다.');
      } catch (e) {
        alert(e.response?.data?.detail || '삭제에 실패했습니다.');
      }
    }
  }
}
</script>

<style scoped>
.job-container {
  max-width: 1440px;
  margin: 0 auto;
  padding: 60px 40px;
  font-family: 'Pretendard', sans-serif;
}

/* 관리자 툴바 */
.admin-toolbar {
  margin-top: 20px;
}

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
.filter-wrapper {
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding: 25px;
  border-radius: 15px;
  background: white;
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
  transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
  cursor: pointer;
}

.card:hover {
  transform: translateY(-8px) scale(1.03);
  box-shadow: 0 15px 30px rgba(0, 0, 0, 0.12);
  border-color: #5d4037;
}

.card-body { padding: 40px 50px; }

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

.company-row {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
}

.company-name-large { font-size: 26px; font-weight: 800; color: #1a1a1a; }
.job-title { font-size: 19px; font-weight: 700; color: #5d4037; margin-bottom: 12px; }

.category-row {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.tag-btn {
  padding: 8px 18px;
  border-radius: 25px;
  border: 1px solid #eee;
  background: white;
  color: #888;
  font-size: 13px;
  cursor: pointer;
}

.tag-btn.active { background: #5d4037; color: white; }

.company-logo-small {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-text-small { color: white; font-size: 16px; font-weight: 800; }

.skill-badge {
  font-size: 12px;
  color: #a68b6a;
  background: #fdfaf7;
  padding: 2px 8px;
  border-radius: 4px;
  margin-right: 5px;
}

.card-footer {
  display: flex;
  gap: 30px;
  padding-top: 20px;
  margin-top: 20px;
  border-top: 1px solid #f5f5f5;
}

.footer-item { display: flex; flex-direction: column; }
.label { font-size: 11px; color: #bbb; }
.value { font-size: 14px; color: #555; font-weight: 600; }

.card-action { padding: 0 40px 30px; }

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
  opacity: 0;
  transform: translateY(2rem);
  transition: all 0.9s cubic-bezier(0.16, 1, 0.3, 1);
}

.reveal.is-visible { opacity: 1; transform: translateY(0); }

@media (max-width: 900px) {
  .job-grid { grid-template-columns: 1fr; }
}
</style>