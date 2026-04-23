<template>
  <header class="navbar-wrap">
    <div class="navbar-shell">
      <div class="navbar-left">
        <RouterLink to="/" class="logo">
          <span class="logo-mark">MiQ</span>
          <span class="logo-copy">
            <strong>Career Board</strong>
            <small>개발자 메인 허브</small>
          </span>
        </RouterLink>

        <nav class="nav-links" aria-label="주요 메뉴">
          <RouterLink to="/posts" class="nav-link">게시판</RouterLink>
          <RouterLink to="/jobs" class="nav-link">채용 공고</RouterLink>
          <RouterLink to="/contests" class="nav-link">공모전</RouterLink>
          <RouterLink to="/community" class="nav-link">커뮤니티</RouterLink>
        </nav>
      </div>

      <div class="navbar-right">
        <div class="search-bar" :class="{ 'search-active': isSearchOpen }">
          <input type="text" class="search-input" placeholder="검색어를 입력하세요" v-model="searchQuery"
            @keyup.enter="handleSearch" ref="searchInputRef" />
          <button class="icon-btn" @click="toggleSearch" aria-label="검색">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <circle cx="11" cy="11" r="8" />
              <path d="m21 21-4.35-4.35" />
            </svg>
          </button>
        </div>

        <template v-if="!authStore.isLoggedIn">
          <RouterLink to="/login" class="btn-ghost">로그인</RouterLink>
          <RouterLink to="/register" class="btn-primary">
            회원가입
            <span class="btn-icon">
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <path d="M5 12h14" />
                <path d="m13 5 7 7-7 7" />
              </svg>
            </span>
          </RouterLink>
        </template>

        <template v-else>
          <div class="user-menu" @click="toggleDropdown" ref="menuRef">
            <div class="user-avatar">
              {{ authStore.user?.username?.[0] ?? '유' }}
            </div>
            <div class="user-copy">
              <strong>{{ authStore.user?.username }}</strong>
              <small>내 보드</small>
            </div>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <path d="m6 9 6 6 6-6" />
            </svg>

            <div v-if="dropdownOpen" class="dropdown">
              <RouterLink to="/profile" class="dropdown-item">내 프로필</RouterLink>
              <button class="dropdown-item danger" @click="handleLogout">로그아웃</button>
            </div>
          </div>
        </template>
      </div>
    </div>
  </header>
</template>

<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
const router = useRouter()
const dropdownOpen = ref(false)
const menuRef = ref(null)

// [추가] 검색 관련 상태
const isSearchOpen = ref(false)
const searchQuery = ref('')
const searchInputRef = ref(null)

// [추가] 검색창 토글 및 자동 포커스
async function toggleSearch() {
  isSearchOpen.value = !isSearchOpen.value
  if (isSearchOpen.value) {
    await nextTick()
    searchInputRef.value?.focus()
  }
}

// [추가] 검색 실행 로직
function handleSearch() {
  if (!searchQuery.value.trim()) return

  router.push({
    path: '/', // 혹은 전체 검색 페이지
    query: { search: searchQuery.value }
  })

  // 검색 후 검색창 닫기 및 초기화 (선택사항)
  isSearchOpen.value = false
  searchQuery.value = ''
}

function toggleDropdown() {
  dropdownOpen.value = !dropdownOpen.value
}

function handleLogout() {
  authStore.logout()
  dropdownOpen.value = false
  router.push('/')
}

function onClickOutside(event) {
  if (menuRef.value && !menuRef.value.contains(event.target)) {
    dropdownOpen.value = false
  }
  const searchBar = document.querySelector('.search-bar')
  if (searchBar && !searchBar.contains(event.target) && isSearchOpen.value) {
    isSearchOpen.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', onClickOutside)
  authStore.fetchMe()
})

onUnmounted(() => {
  document.removeEventListener('click', onClickOutside)
})
</script>

<style scoped>
.navbar-wrap {
  position: sticky;
  top: 0;
  z-index: 40;
  padding: 1rem 0 0;
}

.navbar-shell {
  width: min(1200px, calc(100% - 32px));
  margin: 0 auto;
  padding: 0.8rem 1rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.58);
  background: rgba(255, 251, 246, 0.7);
  backdrop-filter: blur(22px);
  box-shadow:
    0 24px 60px -34px rgba(76, 56, 41, 0.34),
    inset 0 1px 0 rgba(255, 255, 255, 0.8);
}

.navbar-left,
.navbar-right,
.logo,
.nav-links,
.nav-link,
.btn-primary,
.btn-ghost,
.user-menu {
  display: flex;
  align-items: center;
}

.navbar-left,
.logo {
  gap: 0.9rem;
}

.nav-links {
  gap: 0.3rem;
  flex-wrap: wrap;
}

.logo {
  text-decoration: none;
  color: var(--color-ink);
}

.logo-mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 2.85rem;
  height: 2.85rem;
  border-radius: 999px;
  background: linear-gradient(135deg, #312821, #835d43);
  color: #fff8f2;
  font-family: var(--font-display);
  font-size: 1rem;
  font-weight: 700;
  letter-spacing: -0.05em;
  box-shadow: 0 16px 30px -24px rgba(131, 93, 67, 0.85);
}

.logo-copy strong,
.user-copy strong {
  display: block;
  font-size: 0.95rem;
  font-weight: 700;
}

.logo-copy small,
.user-copy small {
  color: var(--color-muted);
  font-size: 0.78rem;
}

.nav-link,
.btn-ghost,
.btn-primary,
.icon-btn,
.user-menu {
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

.nav-link {
  padding: 0.72rem 0.95rem;
  border-radius: 999px;
  color: #5d4a38;
  font-size: 0.92rem;
  font-weight: 600;
  text-decoration: none;
}

.nav-link:hover,
.nav-link.router-link-active {
  background: rgba(196, 142, 102, 0.12);
  color: var(--color-ink);
}

.navbar-right {
  gap: 0.55rem;
}

.icon-btn {
  justify-content: center;
  display: flex;
  align-items: center;
  width: 2.8rem;
  height: 2.8rem;
  border: 0;
  border-radius: 999px;
  flex-shrink: 0;
  background: rgba(255, 255, 255, 0.48);
  color: #5d4a38;
  cursor: pointer;
}

.btn-ghost,
.btn-primary {
  justify-content: center;
  min-height: 2.9rem;
  padding: 0.75rem 1rem;
  border-radius: 999px;
  font-size: 0.92rem;
  font-weight: 600;
  text-decoration: none;
}

.btn-ghost {
  color: var(--color-ink);
}

.btn-primary {
  gap: 0.6rem;
  color: #fff8f2;
  background: linear-gradient(135deg, #2f2722, #7e5a41);
  box-shadow: 0 18px 40px -24px rgba(126, 90, 65, 0.78);
}

.btn-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 1.7rem;
  height: 1.7rem;
  border-radius: 999px;
  background: rgba(255, 248, 242, 0.14);
}

.icon-btn:hover,
.btn-ghost:hover,
.btn-primary:hover,
.user-menu:hover {
  transform: translateY(-1px) scale(1.01);
}

.icon-btn:active,
.btn-primary:active {
  transform: scale(0.98);
}

.user-menu {
  position: relative;
  gap: 0.7rem;
  padding: 0.42rem 0.75rem 0.42rem 0.42rem;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.48);
  cursor: pointer;
}

.user-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 2.25rem;
  height: 2.25rem;
  border-radius: 999px;
  background: linear-gradient(135deg, rgba(196, 142, 102, 0.2), rgba(255, 255, 255, 0.85));
  color: #5d4a38;
  font-size: 0.88rem;
  font-weight: 700;
}

/* [추가] 검색바 컨테이너 */
.search-bar {
  display: flex;
  align-items: center;
  background: rgba(255, 255, 255, 0.48);
  border-radius: 999px;
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
  overflow: hidden;
  width: 2.8rem; /* 초기 상태는 버튼 크기만큼 */
}

/* [추가] 검색 활성화 시 너비 확장 */
.search-bar.search-active {
  width: 15rem; /* 확장될 너비 */
  background: rgba(255, 255, 255, 0.85);
  box-shadow: 0 4px 12px rgba(76, 56, 41, 0.1);
  padding-left: 0.8rem;
}

/* [추가] 입력 필드 스타일 */
.search-input {
  width: 0;
  border: none;
  background: transparent;
  outline: none;
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--color-ink);
  transition: width 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

.search-active .search-input {
  width: 100%;
  margin-right: 0.5rem;
}


/* 모바일 대응: 검색 활성화 시 다른 요소 숨김 (선택 사항) */
@media (max-width: 640px) {
  .search-active {
    position: absolute;
    right: 1rem;
    left: 1rem;
    width: auto !important;
    z-index: 50;
  }
}

.dropdown {
  position: absolute;
  top: calc(100% + 10px);
  right: 0;
  min-width: 11rem;
  padding: 0.45rem;
  border-radius: 1.2rem;
  border: 1px solid rgba(255, 255, 255, 0.72);
  background: rgba(255, 251, 246, 0.94);
  box-shadow: 0 28px 60px -34px rgba(76, 56, 41, 0.34);
}

.dropdown-item {
  width: 100%;
  display: flex;
  align-items: center;
  padding: 0.8rem 0.9rem;
  border: 0;
  border-radius: 0.95rem;
  background: transparent;
  color: var(--color-ink);
  font-size: 0.92rem;
  font-weight: 600;
  text-decoration: none;
  cursor: pointer;
}

.dropdown-item:hover {
  background: rgba(196, 142, 102, 0.12);
}

.danger {
  color: #a8563f;
}

@media (max-width: 900px) {
  .navbar-shell {
    flex-direction: column;
    align-items: stretch;
    border-radius: 2rem;
  }

  .navbar-left,
  .navbar-right {
    justify-content: space-between;
  }

  .nav-links {
    overflow-x: auto;
    flex-wrap: nowrap;
    padding-bottom: 0.15rem;
  }
}

@media (max-width: 640px) {
  .navbar-shell {
    width: min(100% - 24px, 1200px);
    padding: 0.85rem;
  }

  .logo-copy small,
  .user-copy small {
    display: none;
  }

  .icon-btn {
    display: none;
  }
}
</style>
