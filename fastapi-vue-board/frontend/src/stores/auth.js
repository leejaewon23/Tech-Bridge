import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/api/axios'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const token = ref(localStorage.getItem('access_token'))

  const isLoggedIn = computed(() => !!token.value)

  // 앱 초기 로드 시 토큰으로 유저 정보 복원
  async function fetchMe() {
    if (!token.value) return
    try {
      const { data } = await api.get('/auth/me')
      user.value = data
    } catch {
      logout()
    }
  }

  // 회원가입
  async function register(email, username, password) {
    const { data } = await api.post('/auth/signup', { email, username, password })
    return data
  }

  // 로그인
  async function login(email, password) {
    const { data } = await api.post('/auth/login', { email, password })
    token.value = data.access_token
    localStorage.setItem('access_token', data.access_token)
<<<<<<< HEAD
    await fetchMe()
=======

    // 알림 WebSocket 연결
    const { useNotificationStore } = await import('@/stores/notification')
    useNotificationStore().connect(data.access_token)
>>>>>>> develop
  }

  // 로그아웃
  async function logout() {
    // 알림 WebSocket 연결 해제
    const { useNotificationStore } = await import('@/stores/notification')
    useNotificationStore().disconnect()

    user.value = null
    token.value = null
    localStorage.removeItem('access_token')
  }

<<<<<<< HEAD
  return { user, token, isLoggedIn, register, login, logout, fetchMe }
=======
  // 앱 초기 로드 시 이미 로그인된 경우 WebSocket 재연결
  async function initNotifications() {
    if (token.value) {
      const { useNotificationStore } = await import('@/stores/notification')
      useNotificationStore().connect(token.value)
    }
  }

  return { user, token, isLoggedIn, register, login, logout, initNotifications }
>>>>>>> develop
})
