<script setup>
import { useAuthStore } from '@/stores/auth'
import NotificationBell from '@/components/NotificationBell.vue'

const authStore = useAuthStore()
</script>

<template>
  <div>
    <!-- 네비게이션 바: 로그인 상태일 때 알림 벨 표시 -->
    <nav v-if="authStore.isLoggedIn" class="navbar">
      <span class="nav-user">{{ authStore.user?.username }}</span>
      <NotificationBell />
      <button class="logout-btn" @click="authStore.logout()">로그아웃</button>
    </nav>

    <router-view />
  </div>
</template>

<style scoped>
.navbar {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 20px;
  background: #fff;
  border-bottom: 1px solid #e0e0e0;
  position: sticky;
  top: 0;
  z-index: 100;
}

.nav-user {
  font-size: 14px;
  font-weight: 600;
  color: #333;
  margin-right: auto;
}

.logout-btn {
  background: none;
  border: 1px solid #ddd;
  border-radius: 6px;
  padding: 4px 12px;
  cursor: pointer;
  font-size: 13px;
  color: #666;
}

.logout-btn:hover {
  background: #f5f5f5;
}
</style>
