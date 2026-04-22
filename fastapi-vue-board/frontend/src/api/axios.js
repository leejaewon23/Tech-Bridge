import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000',
  headers: { 'Content-Type': 'application/json' },
})

<<<<<<< HEAD
// 요청 인터셉터 - 토큰 자동 첨부
=======
// 요청마다 localStorage에서 토큰을 읽어 Authorization 헤더 자동 추가
>>>>>>> develop
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

<<<<<<< HEAD
// 응답 인터셉터(401) 처리
api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      useAuthStore().logout()
      router.push('/login')
    }
    return Promise.reject(err)
  }
)


=======
>>>>>>> develop
export default api
