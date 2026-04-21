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
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
    // 2. 브라우저 주소창에 /jobs라고 쳤을 때 나올 경로를 설정합니다.
    path: '/jobs',
    name: 'jobs',
    component: JobListView,
    },
    // 공모전
    {
      path: '/contests',
      name: 'contests',
      component: ContestListView,
    },
    // 게시글
    {
      path: '/posts',
      name: 'posts',
      component: PostView,
    },
    //게시글 작성
    {
      path : '/posts/create',
      name : 'post-create',
      component : PostCreateView,
    }
    ,
    {
      path : '/community',
      name : 'community',
      component : CommunityView,
    },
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
      path: '/posts/:id', // :id 가 있어야 특정 번호의 글을 불러올 수 있습니다.
      name: 'PostDetail',
      component: () => import('../views/PostDetailView.vue') // 파일 경로에 맞게 수정
    }
  ],
})

router.beforeEach((to) => {
  const authStore = useAuthStore()
  if (to.meta.guestOnly && authStore.isLoggedIn) return { name: 'home' }
  if (to.meta.requiresAuth && !authStore.isLoggedIn) return { name: 'login' }
})

export default router
