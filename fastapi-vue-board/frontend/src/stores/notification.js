import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/api/axios'

export const useNotificationStore = defineStore('notification', () => {
  const notifications = ref([])
  const ws = ref(null)

  const unreadCount = computed(() => notifications.value.filter(n => !n.is_read).length)

  // ── 알림 목록 불러오기
  async function fetchNotifications() {
    try {
      const { data } = await api.get('/notifications/')
      notifications.value = data
    } catch {
      // 인증 오류 등은 조용히 무시
    }
  }

  // ── 단일 읽음 처리
  async function markRead(id) {
    try {
      await api.patch(`/notifications/${id}/read`)
      const notif = notifications.value.find(n => n.id === id)
      if (notif) notif.is_read = true
    } catch {}
  }

  // ── 전체 읽음 처리
  async function markAllRead() {
    try {
      await api.patch('/notifications/read-all')
      notifications.value.forEach(n => (n.is_read = true))
    } catch {}
  }

  // ── WebSocket 연결 (로그인 후 호출)
  function connect(token) {
    if (ws.value) return // 이미 연결된 경우 중복 방지

    const wsUrl = `ws://localhost:8000/notifications/ws?token=${token}`
    ws.value = new WebSocket(wsUrl)

    ws.value.onmessage = (event) => {
      try {
        const notif = JSON.parse(event.data)
        // 중복 방지 후 맨 앞에 추가
        if (!notifications.value.find(n => n.id === notif.id)) {
          notifications.value.unshift(notif)
        }
      } catch {}
    }

    ws.value.onclose = () => {
      ws.value = null
    }

    ws.value.onerror = () => {
      ws.value?.close()
      ws.value = null
    }

    // 초기 알림 목록 로드
    fetchNotifications()
  }

  // ── WebSocket 연결 해제 (로그아웃 시 호출)
  function disconnect() {
    ws.value?.close()
    ws.value = null
    notifications.value = []
  }

  return {
    notifications,
    unreadCount,
    fetchNotifications,
    markRead,
    markAllRead,
    connect,
    disconnect,
  }
})
