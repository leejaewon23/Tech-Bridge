<template>
  <main class="auth-page">
    <section class="auth-shell">
      <article class="double-shell auth-story">
        <div class="double-core story-core">
          <span class="eyebrow">New Account</span>
          <h1>처음 들어와도 바로 감이 오도록, 가입 경험부터 같은 톤으로 맞췄습니다.</h1>
          <p class="story-copy">
            회원가입 이후에는 메인 보드에서 채용 공고, 공모전, 게시글을 한 흐름 안에서 탐색할 수 있습니다.
            계정을 만들면 관심 정보 저장과 개인 보드 구성이 가능해집니다.
          </p>

          <div class="story-stack">
            <article v-for="item in benefits" :key="item.title" class="story-card">
              <span>{{ item.step }}</span>
              <strong>{{ item.title }}</strong>
              <p>{{ item.description }}</p>
            </article>
          </div>

          <div class="story-quote">
            <p class="quote-label">가입 후 가능한 일</p>
            <strong>관심 공고 저장, 기술 스택 기준 탐색, 개인 보드 관리</strong>
            <p>지원 준비 흐름을 한 번에 관리할 수 있도록 필요한 기능부터 먼저 열어둡니다.</p>
          </div>
        </div>
      </article>

      <article class="double-shell auth-panel">
        <div class="double-core panel-core">
          <div class="panel-header">
            <RouterLink to="/" class="brand">
              <span class="brand-mark">MiQ</span>
              <span class="brand-copy">
                <strong>Career Board</strong>
                <small>개발자 메인 허브</small>
              </span>
            </RouterLink>
            <div>
              <p class="eyebrow">Create Account</p>
              <h2>회원가입</h2>
              <p class="panel-copy">몇 가지 정보만 입력하면 개인 보드와 저장 기능을 바로 사용할 수 있습니다.</p>
            </div>
          </div>

          <form class="auth-form" @submit.prevent="handleRegister">
            <div class="field-group">
              <label for="email">이메일</label>
              <input
                id="email"
                v-model="form.email"
                type="email"
                placeholder="example@email.com"
                :class="{ error: errors.email }"
                autocomplete="email"
              />
              <span v-if="errors.email" class="message error-msg">{{ errors.email }}</span>
            </div>

            <div class="field-group">
              <label for="username">닉네임</label>
              <input
                id="username"
                v-model="form.username"
                type="text"
                placeholder="사용할 닉네임을 입력하세요"
                :class="{ error: errors.username }"
                autocomplete="nickname"
              />
              <span v-if="errors.username" class="message error-msg">{{ errors.username }}</span>
            </div>

            <div class="field-group">
              <label for="password">비밀번호</label>
              <div class="input-wrap">
                <input
                  id="password"
                  v-model="form.password"
                  :type="showPassword ? 'text' : 'password'"
                  placeholder="8자 이상 입력하세요"
                  :class="{ error: errors.password }"
                  autocomplete="new-password"
                />
                <button type="button" class="toggle-pw" @click="showPassword = !showPassword">
                  <svg v-if="!showPassword" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z" />
                    <circle cx="12" cy="12" r="3" />
                  </svg>
                  <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24" />
                    <path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68" />
                    <path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61" />
                    <line x1="2" x2="22" y1="2" y2="22" />
                  </svg>
                </button>
              </div>
              <span v-if="errors.password" class="message error-msg">{{ errors.password }}</span>
            </div>

            <div class="field-group">
              <label for="passwordConfirm">비밀번호 확인</label>
              <div class="input-wrap">
                <input
                  id="passwordConfirm"
                  v-model="form.passwordConfirm"
                  :type="showPasswordConfirm ? 'text' : 'password'"
                  placeholder="비밀번호를 다시 입력하세요"
                  :class="{ error: errors.passwordConfirm }"
                  autocomplete="new-password"
                />
                <button type="button" class="toggle-pw" @click="showPasswordConfirm = !showPasswordConfirm">
                  <svg v-if="!showPasswordConfirm" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z" />
                    <circle cx="12" cy="12" r="3" />
                  </svg>
                  <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24" />
                    <path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68" />
                    <path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61" />
                    <line x1="2" x2="22" y1="2" y2="22" />
                  </svg>
                </button>
              </div>
              <span v-if="errors.passwordConfirm" class="message error-msg">{{ errors.passwordConfirm }}</span>
            </div>

            <p v-if="serverError" class="message server-error">{{ serverError }}</p>

            <button type="submit" class="submit-btn" :disabled="loading">
              <span v-if="loading" class="spinner" />
              <template v-else>
                회원가입하고 시작하기
                <span class="btn-icon">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M5 12h14" />
                    <path d="m13 5 7 7-7 7" />
                  </svg>
                </span>
              </template>
            </button>
          </form>

          <p class="auth-switch">
            이미 계정이 있으신가요?
            <RouterLink to="/login">로그인으로 이동</RouterLink>
          </p>
          <p class="auth-switch admin-register-link">
            관리자 계정이 필요하신가요?
            <RouterLink to="/admin/register">관리자 회원가입 →</RouterLink>
          </p>
        </div>
      </article>
    </section>
  </main>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const benefits = [
  {
    step: '01',
    title: '개인 보드 만들기',
    description: '관심 있는 채용 공고, 공모전, 게시글을 저장하고 다시 빠르게 확인할 수 있습니다.',
  },
  {
    step: '02',
    title: '탐색 흐름 정리',
    description: '관심 기술 스택과 준비 상황에 맞춰 메인 보드에서 필요한 정보부터 확인할 수 있습니다.',
  },
  {
    step: '03',
    title: '지원 준비 집중',
    description: '여러 페이지를 오가지 않아도 지금 필요한 정보만 한 곳에서 모아볼 수 있습니다.',
  },
]

const form = reactive({
  email: '',
  username: '',
  password: '',
  passwordConfirm: '',
})

const errors = reactive({
  email: '',
  username: '',
  password: '',
  passwordConfirm: '',
})

const showPassword = ref(false)
const showPasswordConfirm = ref(false)
const loading = ref(false)
const serverError = ref('')

function validate() {
  let valid = true
  errors.email = ''
  errors.username = ''
  errors.password = ''
  errors.passwordConfirm = ''

  if (!form.email) {
    errors.email = '이메일을 입력해주세요'
    valid = false
  } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) {
    errors.email = '올바른 이메일 형식이 아닙니다'
    valid = false
  }

  if (!form.username) {
    errors.username = '닉네임을 입력해주세요'
    valid = false
  } else if (form.username.length < 2) {
    errors.username = '닉네임은 2자 이상이어야 합니다'
    valid = false
  }

  if (!form.password) {
    errors.password = '비밀번호를 입력해주세요'
    valid = false
  } else if (form.password.length < 8) {
    errors.password = '비밀번호는 8자 이상이어야 합니다'
    valid = false
  }

  if (!form.passwordConfirm) {
    errors.passwordConfirm = '비밀번호 확인을 입력해주세요'
    valid = false
  } else if (form.password !== form.passwordConfirm) {
    errors.passwordConfirm = '비밀번호가 일치하지 않습니다'
    valid = false
  }

  return valid
}

async function handleRegister() {
  if (!validate()) return
  loading.value = true
  serverError.value = ''

  try {
    await authStore.register(form.email, form.username, form.password)
    await authStore.login(form.email, form.password)
    router.push('/')
  } catch (err) {
    serverError.value = err.response?.data?.detail || '회원가입에 실패했습니다. 다시 시도해주세요.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  min-height: calc(100vh - 100px);
  padding: 3rem 0 4rem;
}

.auth-shell {
  width: min(1200px, calc(100% - 32px));
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(0, 0.95fr) minmax(360px, 0.95fr);
  gap: 1rem;
  align-items: stretch;
}

.double-shell {
  padding: 1px;
  border-radius: 2rem;
  background:
    linear-gradient(135deg, rgba(255, 255, 255, 0.78), rgba(255, 255, 255, 0.32)),
    rgba(17, 24, 39, 0.05);
  box-shadow:
    0 30px 80px -42px rgba(43, 31, 18, 0.26),
    inset 0 1px 0 rgba(255, 255, 255, 0.68);
}

.double-core {
  height: 100%;
  border-radius: calc(2rem - 1px);
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.92), rgba(253, 249, 243, 0.86));
  box-shadow: inset 0 1px 1px rgba(255, 255, 255, 0.55);
}

.story-core,
.panel-core {
  padding: 2rem;
}

.eyebrow {
  display: inline-flex;
  align-items: center;
  padding: 0.5rem 0.9rem;
  border-radius: 999px;
  background: rgba(196, 142, 102, 0.12);
  border: 1px solid rgba(196, 142, 102, 0.18);
  color: var(--color-accent);
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.16em;
  text-transform: uppercase;
}

.auth-story h1,
.panel-header h2 {
  font-family: var(--font-display);
  letter-spacing: -0.04em;
  line-height: 1.04;
  color: var(--color-ink);
  text-wrap: balance;
  word-break: keep-all;
}

.auth-story h1 {
  margin-top: 1.35rem;
  font-size: clamp(2.2rem, 4.8vw, 4rem);
}

.story-copy,
.panel-copy,
.story-card p,
.story-quote p,
.auth-switch,
.message {
  color: var(--color-muted);
  line-height: 1.7;
  word-break: keep-all;
}

.story-copy {
  margin-top: 1.1rem;
  max-width: 33rem;
  font-size: 1rem;
}

.story-stack {
  display: grid;
  gap: 0.9rem;
  margin-top: 2rem;
}

.story-card,
.story-quote {
  padding: 1.15rem;
  border-radius: 1.4rem;
  background: rgba(255, 255, 255, 0.62);
  border: 1px solid rgba(89, 69, 51, 0.08);
}

.story-card span,
.quote-label {
  color: var(--color-accent);
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.story-card strong,
.story-quote strong {
  display: block;
  margin-top: 0.5rem;
  font-size: 1rem;
  color: var(--color-ink);
}

.story-card p,
.story-quote p:last-child {
  margin-top: 0.45rem;
  font-size: 0.92rem;
}

.story-quote {
  margin-top: 1rem;
}

.panel-header {
  display: grid;
  gap: 1.5rem;
  margin-bottom: 1.8rem;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 0.9rem;
  text-decoration: none;
  color: var(--color-ink);
}

.brand-mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 3rem;
  height: 3rem;
  border-radius: 999px;
  background: linear-gradient(135deg, #312821, #835d43);
  color: #fff8f2;
  font-family: var(--font-display);
  font-size: 1rem;
  font-weight: 700;
}

.brand-copy strong {
  display: block;
  font-size: 0.95rem;
}

.brand-copy small {
  color: var(--color-muted);
  font-size: 0.8rem;
}

.panel-header h2 {
  margin-top: 0.9rem;
  font-size: clamp(2rem, 3vw, 2.8rem);
}

.panel-copy {
  margin-top: 0.75rem;
  font-size: 0.96rem;
}

.auth-form {
  display: grid;
  gap: 1rem;
}

.field-group {
  display: grid;
  gap: 0.45rem;
}

.field-group label {
  color: var(--color-ink);
  font-size: 0.92rem;
  font-weight: 600;
}

.field-group input {
  width: 100%;
  min-height: 3.45rem;
  padding: 0 1rem;
  border: 1px solid rgba(89, 69, 51, 0.12);
  border-radius: 1rem;
  background: rgba(255, 255, 255, 0.68);
  color: var(--color-ink);
  outline: none;
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

.field-group input:focus {
  border-color: rgba(139, 97, 66, 0.45);
  box-shadow: 0 0 0 4px rgba(196, 142, 102, 0.12);
}

.field-group input.error {
  border-color: rgba(190, 83, 65, 0.55);
}

.input-wrap {
  position: relative;
}

.input-wrap input {
  padding-right: 3rem;
}

.toggle-pw {
  position: absolute;
  right: 0.9rem;
  top: 50%;
  display: inline-flex;
  align-items: center;
  border: 0;
  background: transparent;
  color: var(--color-muted);
  cursor: pointer;
  transform: translateY(-50%);
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

.toggle-pw:hover {
  color: var(--color-accent);
}

.message {
  font-size: 0.85rem;
}

.error-msg {
  color: #b44f3d;
}

.server-error {
  padding: 0.95rem 1rem;
  border-radius: 1rem;
  background: rgba(188, 93, 75, 0.08);
  border: 1px solid rgba(188, 93, 75, 0.18);
  color: #a34d3b;
}

.submit-btn {
  width: 100%;
  min-height: 3.7rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  border: 0;
  border-radius: 999px;
  background: linear-gradient(135deg, #2f2722, #7e5a41);
  color: #fffaf5;
  font-size: 0.98rem;
  font-weight: 600;
  cursor: pointer;
  box-shadow: 0 18px 40px -26px rgba(126, 90, 65, 0.85);
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-2px) scale(1.01);
}

.submit-btn:active:not(:disabled) {
  transform: scale(0.98);
}

.submit-btn:disabled {
  opacity: 0.62;
  cursor: not-allowed;
}

.btn-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 1.9rem;
  height: 1.9rem;
  border-radius: 999px;
  background: rgba(255, 250, 245, 0.14);
}

.spinner {
  width: 18px;
  height: 18px;
  border: 2.5px solid rgba(255, 255, 255, 0.35);
  border-top-color: #ffffff;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

.auth-switch {
  margin-top: 1.2rem;
  text-align: center;
  font-size: 0.94rem;
}

.auth-switch a {
  color: var(--color-accent);
  font-weight: 700;
  text-decoration: none;
}

.admin-register-link {
  margin-top: 0.5rem;
  font-size: 0.85rem;
  opacity: 0.75;
}
.admin-register-link a {
  font-size: 0.85rem;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

@media (max-width: 1024px) {
  .auth-shell {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .auth-page {
    padding-top: 1.5rem;
  }

  .auth-shell {
    width: min(100% - 24px, 1200px);
  }

  .story-core,
  .panel-core {
    padding: 1.3rem;
  }
}
</style>