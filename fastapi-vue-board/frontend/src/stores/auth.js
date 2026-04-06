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
      const { data } = await api.get(`/auth/me?token=${token.value}`)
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
    await fetchMe()
  }

  // 로그아웃
  function logout() {
    user.value = null
    token.value = null
    localStorage.removeItem('access_token')
  }

  return { user, token, isLoggedIn, register, login, logout, fetchMe }
})
