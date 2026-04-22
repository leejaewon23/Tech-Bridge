<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { useNotificationStore } from '@/stores/notification'
import { useRouter } from 'vue-router'

const notifStore = useNotificationStore()
const router = useRouter()
const open = ref(false)

// 벨 외부 클릭 시 닫기
function onClickOutside(e) {
  if (!e.target.closest('.notif-bell')) open.value = false
}

onMounted(() => document.addEventListener('click', onClickOutside))
onUnmounted(() => document.removeEventListener('click', onClickOutside))

function toggle() {
  open.value = !open.value
}

async function handleClick(notif) {
  await notifStore.markRead(notif.id)
  open.value = false

  // 관련 페이지로 이동
  if (notif.related_type === 'community' && notif.related_id) {
    router.push(`/community/${notif.related_id}`)
  } else if (notif.related_type === 'post' && notif.related_id) {
    router.push(`/posts/${notif.related_id}`)
  } else if (notif.related_type === 'chat_room' && notif.related_id) {
    router.push(`/chat/${notif.related_id}`)
  }
}

function displayActor(notif) {
  return notif.actor_name ?? '익명'
}

function formatTime(isoStr) {
  if (!isoStr) return ''
  const d = new Date(isoStr)
  const now = new Date()
  const diff = Math.floor((now - d) / 1000)
  if (diff < 60) return '방금 전'
  if (diff < 3600) return `${Math.floor(diff / 60)}분 전`
  if (diff < 86400) return `${Math.floor(diff / 3600)}시간 전`
  return `${Math.floor(diff / 86400)}일 전`
}
</script>

<template>
  <div class="notif-bell">
    <!-- 벨 아이콘 버튼 -->
    <button class="bell-btn" @click.stop="toggle" aria-label="알림">
      <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24"
        fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/>
        <path d="M13.73 21a2 2 0 0 1-3.46 0"/>
      </svg>
      <span v-if="notifStore.unreadCount > 0" class="badge">
        {{ notifStore.unreadCount > 99 ? '99+' : notifStore.unreadCount }}
      </span>
    </button>

    <!-- 드롭다운 -->
    <div v-if="open" class="notif-dropdown">
      <div class="notif-header">
        <span>알림</span>
        <button v-if="notifStore.unreadCount > 0" class="read-all-btn" @click="notifStore.markAllRead()">
          전체 읽음
        </button>
      </div>

      <div class="notif-list">
        <div v-if="notifStore.notifications.length === 0" class="notif-empty">
          알림이 없습니다.
        </div>

        <div
          v-for="notif in notifStore.notifications"
          :key="notif.id"
          class="notif-item"
          :class="{ unread: !notif.is_read }"
          @click="handleClick(notif)"
        >
          <div class="notif-message">{{ notif.message }}</div>
          <div class="notif-time">{{ formatTime(notif.created_at) }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.notif-bell {
  position: relative;
  display: inline-block;
}

.bell-btn {
  position: relative;
  background: none;
  border: none;
  cursor: pointer;
  padding: 6px;
  color: #444;
  display: flex;
  align-items: center;
}

.bell-btn:hover {
  color: #42b883;
}

.badge {
  position: absolute;
  top: 0;
  right: 0;
  background: #e74c3c;
  color: #fff;
  font-size: 10px;
  font-weight: bold;
  border-radius: 10px;
  padding: 1px 5px;
  min-width: 16px;
  text-align: center;
  line-height: 14px;
}

.notif-dropdown {
  position: absolute;
  top: calc(100% + 8px);
  right: 0;
  width: 320px;
  background: #fff;
  border: 1px solid #e0e0e0;
  border-radius: 10px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.12);
  z-index: 1000;
  overflow: hidden;
}

.notif-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  font-weight: 600;
  font-size: 14px;
  border-bottom: 1px solid #f0f0f0;
}

.read-all-btn {
  background: none;
  border: none;
  cursor: pointer;
  color: #42b883;
  font-size: 12px;
  padding: 0;
}

.read-all-btn:hover {
  text-decoration: underline;
}

.notif-list {
  max-height: 380px;
  overflow-y: auto;
}

.notif-empty {
  padding: 24px;
  text-align: center;
  color: #aaa;
  font-size: 14px;
}

.notif-item {
  padding: 12px 16px;
  cursor: pointer;
  border-bottom: 1px solid #f5f5f5;
  transition: background 0.15s;
}

.notif-item:hover {
  background: #f9f9f9;
}

.notif-item.unread {
  background: #f0faf5;
}

.notif-item.unread:hover {
  background: #e6f5ee;
}

.notif-message {
  font-size: 13px;
  color: #333;
  line-height: 1.4;
}

.notif-time {
  font-size: 11px;
  color: #aaa;
  margin-top: 4px;
}
</style>
