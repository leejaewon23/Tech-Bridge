<template>
  <main class="auth-page">
    <section class="auth-shell">
      <article class="double-shell auth-story">
        <div class="double-core story-core">
          <span class="eyebrow">Welcome Back</span>
          <h1>지원 준비 흐름을 끊지 않도록, 바로 이어서 시작하세요.</h1>
          <p class="story-copy">
            관심 공고와 저장한 게시글, 마감이 가까운 공모전까지 한 번에 이어서 확인할 수 있습니다.
            메인 페이지와 같은 흐름으로 로그인 경험도 다시 다듬었습니다.
          </p>

          <div class="story-grid">
            <article v-for="item in highlights" :key="item.title" class="story-card">
              <span>{{ item.step }}</span>
              <strong>{{ item.title }}</strong>
              <p>{{ item.description }}</p>
            </article>
          </div>

          <div class="story-brief">
            <p class="brief-label">오늘 바로 확인할 수 있는 내용</p>
            <ul>
              <li>저장한 채용 공고와 최근 본 글을 빠르게 이어보기</li>
              <li>관심 기술 스택 중심으로 메인 보드 다시 정렬</li>
              <li>마감 임박 공모전과 인증 관련 인기 글 우선 확인</li>
            </ul>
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
              <p class="eyebrow">Login</p>
              <h2>로그인</h2>
              <p class="panel-copy">이전 탐색 기록과 개인 보드를 그대로 이어서 확인해보세요.</p>
            </div>
          </div>

          <form class="auth-form" @submit.prevent="handleLogin">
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
              <div class="field-head">
                <label for="password">비밀번호</label>
                <button type="button" class="text-link" @click="openModal('findPassword')">비밀번호 찾기</button>
              </div>
              <div class="input-wrap">
                <input
                  id="password"
                  v-model="form.password"
                  :type="showPassword ? 'text' : 'password'"
                  placeholder="비밀번호를 입력하세요"
                  :class="{ error: errors.password }"
                  autocomplete="current-password"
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

            <p v-if="serverError" class="message server-error">{{ serverError }}</p>

            <button type="submit" class="submit-btn" :disabled="loading">
              <span v-if="loading" class="spinner" />
              <template v-else>
                로그인하고 보드 이어보기
                <span class="btn-icon">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M5 12h14" />
                    <path d="m13 5 7 7-7 7" />
                  </svg>
                </span>
              </template>
            </button>
          </form>

          <div class="aux-links">
            <button class="text-link" @click="openModal('findId')">아이디 찾기</button>
            <span class="separator" />
            <button class="text-link" @click="openModal('findPassword')">비밀번호 재설정</button>
          </div>

          <p class="auth-switch">
            계정이 아직 없으신가요?
            <RouterLink to="/register">회원가입으로 이동</RouterLink>
          </p>
        </div>
      </article>
    </section>

    <Teleport to="body">
      <div v-if="modal" class="modal-backdrop" @click.self="closeModal">
        <div class="double-shell modal-shell">
          <div class="double-core modal">
            <template v-if="modal === 'findId'">
              <div class="modal-header">
                <div>
                  <p class="eyebrow">Find ID</p>
                  <h3>아이디 찾기</h3>
                </div>
                <button class="modal-close" @click="closeModal">✕</button>
              </div>
              <p class="modal-copy">가입에 사용한 닉네임을 입력하면 등록된 이메일을 안내해드립니다.</p>
              <div class="field-group">
                <label>닉네임</label>
                <input v-model="findIdForm.username" type="text" placeholder="닉네임을 입력하세요" @keyup.enter="handleFindId" />
              </div>
              <p v-if="findIdResult" class="message result-box">{{ findIdResult }}</p>
              <p v-if="findIdError" class="message error-msg">{{ findIdError }}</p>
              <button class="submit-btn" :disabled="findIdLoading" @click="handleFindId">
                <span v-if="findIdLoading" class="spinner" />
                <template v-else>이메일 확인</template>
              </button>
            </template>

            <template v-else-if="modal === 'findPassword'">
              <div class="modal-header">
                <div>
                  <p class="eyebrow">Reset Password</p>
                  <h3>비밀번호 재설정</h3>
                </div>
                <button class="modal-close" @click="closeModal">✕</button>
              </div>
              <p class="modal-copy">가입한 이메일을 확인한 뒤 새 비밀번호를 설정할 수 있습니다.</p>
              <div class="field-group">
                <label>이메일</label>
                <input v-model="resetForm.email" type="email" placeholder="example@email.com" @keyup.enter="handleFindPassword" />
              </div>
              <p v-if="findPwError" class="message error-msg">{{ findPwError }}</p>
              <button class="submit-btn" :disabled="findPwLoading" @click="handleFindPassword">
                <span v-if="findPwLoading" class="spinner" />
                <template v-else>이메일 확인</template>
              </button>
            </template>

            <template v-else-if="modal === 'resetPassword'">
              <div class="modal-header">
                <div>
                  <p class="eyebrow">Set Password</p>
                  <h3>새 비밀번호 설정</h3>
                </div>
                <button class="modal-close" @click="closeModal">✕</button>
              </div>
              <p class="modal-copy"><strong>{{ resetForm.email }}</strong> 계정에 사용할 새 비밀번호를 입력해주세요.</p>
              <div class="field-group">
                <label>새 비밀번호</label>
                <div class="input-wrap">
                  <input
                    v-model="resetForm.newPassword"
                    :type="showNewPw ? 'text' : 'password'"
                    placeholder="8자 이상 입력하세요"
                  />
                  <button type="button" class="toggle-pw" @click="showNewPw = !showNewPw">
                    <svg v-if="!showNewPw" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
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
              </div>
              <div class="field-group">
                <label>새 비밀번호 확인</label>
                <input
                  v-model="resetForm.confirmPassword"
                  type="password"
                  placeholder="비밀번호를 다시 입력하세요"
                  @keyup.enter="handleResetPassword"
                />
              </div>
              <p v-if="resetError" class="message error-msg">{{ resetError }}</p>
              <button class="submit-btn" :disabled="resetLoading" @click="handleResetPassword">
                <span v-if="resetLoading" class="spinner" />
                <template v-else>비밀번호 변경</template>
              </button>
            </template>

            <template v-else-if="modal === 'done'">
              <div class="done-wrap">
                <div class="done-icon">✓</div>
                <h3>{{ doneMessage }}</h3>
                <button class="submit-btn" @click="closeModal">확인</button>
              </div>
            </template>
          </div>
        </div>
      </div>
    </Teleport>
  </main>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/api/axios'

const router = useRouter()
const authStore = useAuthStore()

const highlights = [
  {
    step: '01',
    title: '저장한 탐색 흐름 이어보기',
    description: '관심 공고와 커뮤니티 글을 다시 찾을 필요 없이 로그인 직후 바로 이어서 확인할 수 있습니다.',
  },
  {
    step: '02',
    title: '개인 보드 기준으로 정리',
    description: '관심 기술 스택과 마감 일정 중심으로 메인 보드가 다시 정렬됩니다.',
  },
  {
    step: '03',
    title: '지원 준비 속도 높이기',
    description: '마감이 가까운 공고와 실무형 인기 글을 먼저 보며 우선순위를 빠르게 정할 수 있습니다.',
  },
]

const form = reactive({ email: '', password: '' })
const errors = reactive({ email: '', password: '' })
const showPassword = ref(false)
const loading = ref(false)
const serverError = ref('')

function getErrorMessage(err, fallback) {
  const detail = err.response?.data?.detail
  if (typeof detail === 'string') return detail
  if (Array.isArray(detail)) return detail.map((item) => item.msg).filter(Boolean).join(', ') || fallback
  return fallback
}

function validate() {
  let valid = true
  errors.email = ''
  errors.password = ''
  if (!form.email) {
    errors.email = '이메일을 입력해주세요'
    valid = false
  }
  if (!form.password) {
    errors.password = '비밀번호를 입력해주세요'
    valid = false
  }
  return valid
}

async function handleLogin() {
  if (!validate()) return
  loading.value = true
  serverError.value = ''
  try {
    await authStore.login(form.email, form.password)
    router.push('/')
  } catch (err) {
    serverError.value = getErrorMessage(err, '로그인에 실패했습니다. 다시 시도해주세요.')
  } finally {
    loading.value = false
  }
}

const modal = ref(null)
const doneMessage = ref('')

function openModal(type) {
  modal.value = type
  findIdForm.username = ''
  findIdResult.value = ''
  findIdError.value = ''
  resetForm.email = ''
  resetForm.newPassword = ''
  resetForm.confirmPassword = ''
  findPwError.value = ''
  resetError.value = ''
}

function closeModal() {
  modal.value = null
}

const findIdForm = reactive({ username: '' })
const findIdResult = ref('')
const findIdError = ref('')
const findIdLoading = ref(false)

async function handleFindId() {
  if (!findIdForm.username) {
    findIdError.value = '닉네임을 입력해주세요'
    return
  }
  findIdLoading.value = true
  findIdError.value = ''
  findIdResult.value = ''
  try {
    const { data } = await api.post('/auth/find-id', { username: findIdForm.username })
    findIdResult.value = `가입하신 이메일은 ${data.email} 입니다`
  } catch (err) {
    findIdError.value = err.response?.data?.detail || '해당 닉네임을 찾을 수 없습니다'
  } finally {
    findIdLoading.value = false
  }
}

const resetForm = reactive({ email: '', newPassword: '', confirmPassword: '' })
const findPwError = ref('')
const findPwLoading = ref(false)
const resetError = ref('')
const resetLoading = ref(false)
const showNewPw = ref(false)

async function handleFindPassword() {
  if (!resetForm.email) {
    findPwError.value = '이메일을 입력해주세요'
    return
  }
  findPwLoading.value = true
  findPwError.value = ''
  try {
    await api.post('/auth/find-password', { email: resetForm.email })
    modal.value = 'resetPassword'
  } catch (err) {
    findPwError.value = err.response?.data?.detail || '해당 이메일을 찾을 수 없습니다'
  } finally {
    findPwLoading.value = false
  }
}

async function handleResetPassword() {
  resetError.value = ''
  if (!resetForm.newPassword || resetForm.newPassword.length < 8) {
    resetError.value = '비밀번호는 8자 이상이어야 합니다'
    return
  }
  if (resetForm.newPassword !== resetForm.confirmPassword) {
    resetError.value = '비밀번호가 일치하지 않습니다'
    return
  }
  resetLoading.value = true
  try {
    await api.patch('/auth/reset-password', {
      email: resetForm.email,
      new_password: resetForm.newPassword,
    })
    doneMessage.value = '비밀번호가 성공적으로 변경되었습니다'
    modal.value = 'done'
  } catch (err) {
    resetError.value = err.response?.data?.detail || '비밀번호 변경에 실패했습니다'
  } finally {
    resetLoading.value = false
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
  grid-template-columns: minmax(0, 1.05fr) minmax(360px, 0.95fr);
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
.panel-header h2,
.modal h3 {
  font-family: var(--font-display);
  letter-spacing: -0.04em;
  line-height: 1.04;
  color: var(--color-ink);
  text-wrap: balance;
  word-break: keep-all;
}

.auth-story h1 {
  margin-top: 1.35rem;
  font-size: clamp(2.4rem, 5vw, 4.4rem);
}

.story-copy,
.panel-copy,
.story-card p,
.story-brief li,
.auth-switch,
.modal-copy,
.message {
  color: var(--color-muted);
  line-height: 1.7;
  word-break: keep-all;
}

.story-copy {
  margin-top: 1.1rem;
  max-width: 34rem;
  font-size: 1rem;
}

.story-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.9rem;
  margin-top: 2rem;
}

.story-card,
.story-brief {
  padding: 1.15rem;
  border-radius: 1.4rem;
  background: rgba(255, 255, 255, 0.62);
  border: 1px solid rgba(89, 69, 51, 0.08);
}

.story-card span,
.brief-label {
  color: var(--color-accent);
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.story-card strong {
  display: block;
  margin-top: 0.5rem;
  font-size: 1rem;
  color: var(--color-ink);
}

.story-card p {
  margin-top: 0.45rem;
  font-size: 0.92rem;
}

.story-brief {
  margin-top: 1rem;
}

.story-brief ul {
  margin: 0.9rem 0 0;
  padding-left: 1.1rem;
}

.story-brief li + li {
  margin-top: 0.55rem;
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

.field-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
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

.toggle-pw,
.text-link,
.modal-close {
  border: 0;
  background: transparent;
  cursor: pointer;
  transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}

.toggle-pw {
  position: absolute;
  right: 0.9rem;
  top: 50%;
  display: inline-flex;
  align-items: center;
  color: var(--color-muted);
  transform: translateY(-50%);
}

.toggle-pw:hover,
.text-link:hover,
.modal-close:hover {
  color: var(--color-accent);
}

.text-link {
  padding: 0;
  color: var(--color-muted);
  font-size: 0.88rem;
  font-weight: 600;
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

.aux-links {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.8rem;
  margin-top: 1rem;
}

.separator {
  width: 4px;
  height: 4px;
  border-radius: 999px;
  background: rgba(116, 101, 86, 0.35);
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

.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 50;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  background: rgba(28, 20, 13, 0.32);
  backdrop-filter: blur(14px);
}

.modal-shell {
  width: min(100%, 430px);
}

.modal {
  padding: 1.6rem;
  display: grid;
  gap: 1rem;
}

.modal-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
}

.modal h3 {
  margin-top: 0.85rem;
  font-size: 1.8rem;
}

.modal-copy {
  font-size: 0.95rem;
}

.modal-close {
  color: var(--color-muted);
  font-size: 1rem;
}

.result-box {
  padding: 0.95rem 1rem;
  border-radius: 1rem;
  background: rgba(139, 97, 66, 0.08);
  border: 1px solid rgba(139, 97, 66, 0.16);
  color: var(--color-accent);
}

.done-wrap {
  display: grid;
  gap: 1rem;
  text-align: center;
}

.done-icon {
  width: 4rem;
  height: 4rem;
  margin: 0 auto;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 999px;
  background: rgba(139, 97, 66, 0.12);
  color: var(--color-accent);
  font-size: 1.6rem;
  font-weight: 700;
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

  .story-grid {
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
