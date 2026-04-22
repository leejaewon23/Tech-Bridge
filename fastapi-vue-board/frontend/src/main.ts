import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router/index.js'
import './assets/main.css'

const app = createApp(App)
const pinia = createPinia()

app.use(pinia)
app.use(router)
app.mount('#app')
<<<<<<< HEAD
=======

// 앱 시작 시 이미 로그인된 경우 알림 WebSocket 재연결
import { useAuthStore } from '@/stores/auth'
useAuthStore().initNotifications()
>>>>>>> develop
