import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import JobListView from '../views/JobListView.vue'
import ContestListView from '../views/ContestListView.vue'
import PostView from '../views/PostView.vue'
import PostCreateView from '../views/PostCreateView.vue'
import CommunityView from '../views/CommunityView.vue'
import { useAuthStore } from '../stores/auth'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/jobs', name: 'jobs', component: JobListView },
    { path: '/contests', name: 'contests', component: ContestListView },
    { path: '/posts', name: 'posts', component: PostView },
    { path: '/posts/create', name: 'post-create', component: PostCreateView, meta: { requiresAuth: true } }, // 글쓰기는 로그인이 필요하겠죠?
    { path: '/community', name: 'community', component: CommunityView },
    {
      path: '/login',
      name: 'login',
      component: () => import('../views/LoginView.vue'),
      meta: { guestOnly: true },
    },
    {
      path: '/register',
      name: 'register',
      component: () => import('../views/RegisterView.vue'),
      meta: { guestOnly: true },
    },
    {
      path: '/profile',
      name: 'profile',
      component: () => import('../views/ProfileView.vue'),
      meta: { requiresAuth: true },
    },
    {
      path: '/posts/:id',
      name: 'PostDetail',
      component: () => import('../views/PostDetailView.vue')
    },
    // ... 상단 import 생략
    {
      path: '/faq',
      name: 'faq',
      // 위에서 만든 파일을 연결합니다
      component: () => import('../views/AiChatView.vue')
    },
  ],
})

router.beforeEach((to) => {
  const authStore = useAuthStore()
  if (to.meta.guestOnly && authStore.isLoggedIn) return { name: 'home' }
  if (to.meta.requiresAuth && !authStore.isLoggedIn) return { name: 'login' }
})

export default router