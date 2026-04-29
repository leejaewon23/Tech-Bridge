<template>
  <main class="auth-page">
    <section class="auth-shell">

      <article class="auth-story">
        <div class="story-core">
          <span class="eyebrow">ADMIN ONLY</span>
          <h1>관리자 계정을 만들어 플랫폼을 관리하세요.</h1>
          <p class="story-copy">
            관리자 코드가 있어야 가입할 수 있습니다.
            채용공고, 공모전 등록 및 신고 처리 기능을 사용할 수 있습니다.
          </p>
        </div>
      </article>

      <article class="auth-panel">
        <div class="panel-core">
          <div class="panel-header">
            <RouterLink to="/" class="brand">
              <span class="brand-mark">MiQ</span>
              <span class="brand-copy">
                <strong>Career Board</strong>
                <small>관리자 전용</small>
              </span>
            </RouterLink>
            <div>
              <p class="eyebrow">Admin Register</p>
              <h2>관리자 회원가입</h2>
            </div>
          </div>

          <form class="auth-form" @submit.prevent="handleRegister">
            <div class="field-group">
              <label for="email">이메일</label>
              <input
                id="email"
                v-model="form.email"
                type="email"
                placeholder="admin@example.com"
                :class="{ error: errors.email }"
              />
              <span v-if="errors.email" class="error-msg">{{ errors.email }}</span>
            </div>

            <div class="field-group">
              <label for="username">사용자명</label>
              <input
                id="username"
                v-model="form.username"
                type="text"
                placeholder="관리자 닉네임"
                :class="{ error: errors.username }"
              />
              <span v-if="errors.username" class="error-msg">{{ errors.username }}</span>
            </div>

            <div class="field-group">
              <label for="password">비밀번호</label>
              <input
                id="password"
                v-model="form.password"
                type="password"
                placeholder="••••••••"
                :class="{ error: errors.password }"
              />
              <span v-if="errors.password" class="error-msg">{{ errors.password }}</span>
            </div>

            <div class="field-group admin-code-group">
              <label for="adminSecret">관리자 코드</label>
              <input
                id="adminSecret"
                v-model="form.adminSecret"
                type="password"
                placeholder="관리자 코드 입력"
                :class="{ error: errors.adminSecret }"
              />
              <span v-if="errors.adminSecret" class="error-msg">{{ errors.adminSecret }}</span>
              <p class="field-hint">⚠️ 관리자 코드는 .env 파일의 ADMIN_SECRET 값입니다.</p>
            </div>

            <p v-if="serverError" class="server-error">{{ serverError }}</p>
            <p v-if="successMsg" class="success-msg">{{ successMsg }}</p>

            <button type="submit" class="submit-btn" :disabled="loading">
              {{ loading ? '처리 중...' : '관리자 계정 만들기' }}
            </button>

            <p class="switch-link">
              이미 계정이 있나요? <RouterLink to="/login">로그인</RouterLink>
            </p>
          </form>
        </div>
      </article>

    </section>
  </main>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const form = ref({ email: '', username: '', password: '', adminSecret: '' })
const errors = ref({})
const serverError = ref('')
const successMsg = ref('')
const loading = ref(false)

function validate() {
  errors.value = {}
  if (!form.value.email) errors.value.email = '이메일을 입력해주세요.'
  if (!form.value.username) errors.value.username = '사용자명을 입력해주세요.'
  if (!form.value.password || form.value.password.length < 6)
    errors.value.password = '비밀번호는 6자 이상이어야 합니다.'
  if (!form.value.adminSecret) errors.value.adminSecret = '관리자 코드를 입력해주세요.'
  return Object.keys(errors.value).length === 0
}

async function handleRegister() {
  if (!validate()) return
  loading.value = true
  serverError.value = ''
  successMsg.value = ''
  try {
    await authStore.adminRegister(
      form.value.email,
      form.value.username,
      form.value.password,
      form.value.adminSecret
    )
    successMsg.value = '관리자 계정이 생성되었습니다! 로그인 페이지로 이동합니다.'
    setTimeout(() => router.push('/login'), 1500)
  } catch (e) {
    serverError.value = e.response?.data?.detail || '회원가입에 실패했습니다. 관리자 코드를 확인해주세요.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f8f6f3;
  padding: 40px 20px;
}

.auth-shell {
  display: flex;
  max-width: 960px;
  width: 100%;
  background: white;
  border-radius: 28px;
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(0,0,0,0.08);
}

.auth-story {
  flex: 1;
  background: linear-gradient(135deg, #3e2723 0%, #5d4037 100%);
  padding: 60px 50px;
  display: flex;
  align-items: center;
}

.story-core {
  color: white;
}

.eyebrow {
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 3px;
  color: #ffcc80;
  display: block;
  margin-bottom: 20px;
}

.story-core h1 {
  font-size: 28px;
  font-weight: 800;
  line-height: 1.4;
  margin-bottom: 20px;
}

.story-copy {
  font-size: 15px;
  color: rgba(255,255,255,0.75);
  line-height: 1.7;
}

.auth-panel {
  flex: 1;
  padding: 60px 50px;
}

.panel-header {
  margin-bottom: 40px;
}

.brand {
  display: flex;
  align-items: center;
  gap: 12px;
  text-decoration: none;
  margin-bottom: 30px;
}

.brand-mark {
  font-size: 24px;
  font-weight: 900;
  color: #5d4037;
}

.brand-copy strong {
  display: block;
  font-size: 14px;
  color: #1a1a1a;
}

.brand-copy small {
  font-size: 12px;
  color: #aaa;
}

.panel-header h2 {
  font-size: 26px;
  font-weight: 800;
  color: #1a1a1a;
  margin-top: 8px;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.field-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.field-group label {
  font-size: 14px;
  font-weight: 700;
  color: #333;
}

.field-group input {
  padding: 14px 16px;
  border: 1.5px solid #e0d8d0;
  border-radius: 12px;
  font-size: 15px;
  outline: none;
  transition: border-color 0.2s;
  background: #fdfaf7;
}

.field-group input:focus {
  border-color: #5d4037;
}

.field-group input.error {
  border-color: #e53935;
}

.admin-code-group input {
  border-color: #ff9800;
  background: #fff8f0;
}

.admin-code-group input:focus {
  border-color: #e65100;
}

.field-hint {
  font-size: 12px;
  color: #e65100;
  margin-top: 2px;
}

.error-msg {
  font-size: 13px;
  color: #e53935;
}

.server-error {
  font-size: 14px;
  color: #e53935;
  background: #ffebee;
  padding: 12px 16px;
  border-radius: 10px;
  text-align: center;
}

.success-msg {
  font-size: 14px;
  color: #2e7d32;
  background: #e8f5e9;
  padding: 12px 16px;
  border-radius: 10px;
  text-align: center;
}

.submit-btn {
  padding: 16px;
  background: #5d4037;
  color: white;
  border: none;
  border-radius: 14px;
  font-size: 16px;
  font-weight: 700;
  cursor: pointer;
  transition: background 0.2s;
  margin-top: 4px;
}

.submit-btn:hover:not(:disabled) {
  background: #3e2723;
}

.submit-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.switch-link {
  text-align: center;
  font-size: 14px;
  color: #888;
}

.switch-link a {
  color: #5d4037;
  font-weight: 700;
  text-decoration: none;
}

@media (max-width: 700px) {
  .auth-shell { flex-direction: column; }
  .auth-story { display: none; }
}
</style>