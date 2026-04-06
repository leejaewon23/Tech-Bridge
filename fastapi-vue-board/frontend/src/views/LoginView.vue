<template>
  <div class="auth-page">
    <div class="auth-card">
      <div class="auth-header">
        <RouterLink to="/" class="logo">MiQ</RouterLink>
        <h1>로그인</h1>
        <p>개발자 커리어 플랫폼에 오신 걸 환영해요</p>
      </div>

      <form @submit.prevent="handleLogin" class="auth-form">
        <div class="form-group">
          <label for="email">이메일</label>
          <input
            id="email"
            v-model="form.email"
            type="email"
            placeholder="example@email.com"
            :class="{ error: errors.email }"
            autocomplete="email"
          />
          <span v-if="errors.email" class="error-msg">{{ errors.email }}</span>
        </div>

        <div class="form-group">
          <label for="password">비밀번호</label>
          <div class="input-wrapper">
            <input
              id="password"
              v-model="form.password"
              :type="showPassword ? 'text' : 'password'"
              placeholder="비밀번호를 입력하세요"
              :class="{ error: errors.password }"
              autocomplete="current-password"
            />
            <button type="button" class="toggle-pw" @click="showPassword = !showPassword">
              <svg v-if="!showPassword" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z" /><circle cx="12" cy="12" r="3" />
              </svg>
              <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24" /><path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68" /><path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61" /><line x1="2" x2="22" y1="2" y2="22" />
              </svg>
            </button>
          </div>
          <span v-if="errors.password" class="error-msg">{{ errors.password }}</span>
        </div>

        <p v-if="serverError" class="server-error">{{ serverError }}</p>

        <button type="submit" class="btn-submit" :disabled="loading">
          <span v-if="loading" class="spinner"></span>
          <span v-else>로그인</span>
        </button>
      </form>

      <div class="find-links">
        <button class="find-btn" @click="openModal('findId')">아이디 찾기</button>
        <span class="divider">·</span>
        <button class="find-btn" @click="openModal('findPassword')">비밀번호 찾기</button>
      </div>

      <p class="auth-switch">
        계정이 없으신가요?
        <RouterLink to="/register">회원가입</RouterLink>
      </p>
    </div>

    <!-- 모달 -->
    <Teleport to="body">
      <div v-if="modal" class="modal-backdrop" @click.self="closeModal">
        <div class="modal">
          <!-- 아이디 찾기 -->
          <template v-if="modal === 'findId'">
            <div class="modal-header">
              <h2>아이디(이메일) 찾기</h2>
              <button class="modal-close" @click="closeModal">✕</button>
            </div>
            <p class="modal-desc">가입 시 사용한 닉네임을 입력하면 이메일을 알려드려요.</p>
            <div class="form-group">
              <label>닉네임</label>
              <input v-model="findIdForm.username" type="text" placeholder="닉네임을 입력하세요" @keyup.enter="handleFindId" />
            </div>
            <p v-if="findIdResult" class="result-box">{{ findIdResult }}</p>
            <p v-if="findIdError" class="error-msg">{{ findIdError }}</p>
            <button class="btn-submit" :disabled="findIdLoading" @click="handleFindId">
              <span v-if="findIdLoading" class="spinner"></span>
              <span v-else>찾기</span>
            </button>
          </template>

          <!-- 비밀번호 찾기 Step 1: 이메일 확인 -->
          <template v-else-if="modal === 'findPassword'">
            <div class="modal-header">
              <h2>비밀번호 재설정</h2>
              <button class="modal-close" @click="closeModal">✕</button>
            </div>
            <p class="modal-desc">가입한 이메일을 입력하면 비밀번호를 재설정할 수 있어요.</p>
            <div class="form-group">
              <label>이메일</label>
              <input v-model="resetForm.email" type="email" placeholder="example@email.com" @keyup.enter="handleFindPassword" />
            </div>
            <p v-if="findPwError" class="error-msg">{{ findPwError }}</p>
            <button class="btn-submit" :disabled="findPwLoading" @click="handleFindPassword">
              <span v-if="findPwLoading" class="spinner"></span>
              <span v-else>확인</span>
            </button>
          </template>

          <!-- 비밀번호 재설정 Step 2: 새 비밀번호 입력 -->
          <template v-else-if="modal === 'resetPassword'">
            <div class="modal-header">
              <h2>새 비밀번호 설정</h2>
              <button class="modal-close" @click="closeModal">✕</button>
            </div>
            <p class="modal-desc">
              <strong>{{ resetForm.email }}</strong> 계정의 새 비밀번호를 입력하세요.
            </p>
            <div class="form-group">
              <label>새 비밀번호</label>
              <div class="input-wrapper">
                <input
                  v-model="resetForm.newPassword"
                  :type="showNewPw ? 'text' : 'password'"
                  placeholder="8자 이상 입력하세요"
                />
                <button type="button" class="toggle-pw" @click="showNewPw = !showNewPw">
                  <svg v-if="!showNewPw" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z" /><circle cx="12" cy="12" r="3" />
                  </svg>
                  <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24" /><path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68" /><path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61" /><line x1="2" x2="22" y1="2" y2="22" />
                  </svg>
                </button>
              </div>
            </div>
            <div class="form-group">
              <label>새 비밀번호 확인</label>
              <input
                v-model="resetForm.confirmPassword"
                type="password"
                placeholder="비밀번호를 다시 입력하세요"
                @keyup.enter="handleResetPassword"
              />
            </div>
            <p v-if="resetError" class="error-msg">{{ resetError }}</p>
            <button class="btn-submit" :disabled="resetLoading" @click="handleResetPassword">
              <span v-if="resetLoading" class="spinner"></span>
              <span v-else>비밀번호 변경</span>
            </button>
          </template>

          <!-- 완료 -->
          <template v-else-if="modal === 'done'">
            <div class="done-wrap">
              <div class="done-icon">✓</div>
              <h2>{{ doneMessage }}</h2>
              <button class="btn-submit" @click="closeModal">확인</button>
            </div>
          </template>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/api/axios'

const router = useRouter()
const authStore = useAuthStore()

// 로그인 폼
const form = reactive({ email: '', password: '' })
const errors = reactive({ email: '', password: '' })
const showPassword = ref(false)
const loading = ref(false)
const serverError = ref('')

function validate() {
  let valid = true
  errors.email = ''
  errors.password = ''
  if (!form.email) { errors.email = '이메일을 입력해주세요'; valid = false }
  if (!form.password) { errors.password = '비밀번호를 입력해주세요'; valid = false }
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
    serverError.value = err.response?.data?.detail || '로그인에 실패했습니다. 다시 시도해주세요.'
  } finally {
    loading.value = false
  }
}

// 모달
const modal = ref(null)
const doneMessage = ref('')

function openModal(type) {
  modal.value = type
  // 상태 초기화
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

// 아이디 찾기
const findIdForm = reactive({ username: '' })
const findIdResult = ref('')
const findIdError = ref('')
const findIdLoading = ref(false)

async function handleFindId() {
  if (!findIdForm.username) { findIdError.value = '닉네임을 입력해주세요'; return }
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

// 비밀번호 찾기
const resetForm = reactive({ email: '', newPassword: '', confirmPassword: '' })
const findPwError = ref('')
const findPwLoading = ref(false)
const resetError = ref('')
const resetLoading = ref(false)
const showNewPw = ref(false)

async function handleFindPassword() {
  if (!resetForm.email) { findPwError.value = '이메일을 입력해주세요'; return }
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
    resetError.value = '비밀번호는 8자 이상이어야 합니다'; return
  }
  if (resetForm.newPassword !== resetForm.confirmPassword) {
    resetError.value = '비밀번호가 일치하지 않습니다'; return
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
  min-height: calc(100vh - 64px);
  background: linear-gradient(160deg, #eef2ff 0%, #e0e7ff 50%, #ede9fe 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 40px 16px;
}

.auth-card {
  background: #ffffff;
  border-radius: 20px;
  padding: 40px;
  width: 100%;
  max-width: 440px;
  box-shadow: 0 8px 40px rgba(79, 70, 229, 0.1);
}

.auth-header {
  text-align: center;
  margin-bottom: 32px;
}

.logo {
  display: inline-block;
  font-size: 24px;
  font-weight: 800;
  color: #111827;
  text-decoration: none;
  margin-bottom: 16px;
}

.auth-header h1 {
  font-size: 24px;
  font-weight: 700;
  color: #111827;
  margin-bottom: 6px;
}

.auth-header p {
  font-size: 14px;
  color: #6b7280;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-group label {
  font-size: 14px;
  font-weight: 600;
  color: #374151;
}

.form-group input {
  height: 46px;
  padding: 0 14px;
  border: 1.5px solid #e5e7eb;
  border-radius: 10px;
  font-size: 15px;
  color: #111827;
  outline: none;
  transition: border-color 0.15s;
  width: 100%;
}

.form-group input:focus {
  border-color: #6366f1;
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
}

.form-group input.error {
  border-color: #ef4444;
}

.input-wrapper {
  position: relative;
}

.input-wrapper input {
  padding-right: 44px;
}

.toggle-pw {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  border: none;
  background: transparent;
  cursor: pointer;
  color: #9ca3af;
  display: flex;
  align-items: center;
  padding: 0;
  transition: color 0.15s;
}

.toggle-pw:hover { color: #6366f1; }

.error-msg { font-size: 12px; color: #ef4444; }

.server-error {
  font-size: 13px;
  color: #ef4444;
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 8px;
  padding: 10px 14px;
  text-align: center;
}

.btn-submit {
  height: 50px;
  background: #3b82f6;
  color: #ffffff;
  border: none;
  border-radius: 12px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.15s;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  margin-top: 4px;
}

.btn-submit:hover:not(:disabled) { background: #2563eb; }
.btn-submit:disabled { opacity: 0.6; cursor: not-allowed; }

.spinner {
  width: 20px;
  height: 20px;
  border: 2.5px solid rgba(255, 255, 255, 0.4);
  border-top-color: #ffffff;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }

.find-links {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-top: 16px;
}

.find-btn {
  background: none;
  border: none;
  font-size: 13px;
  color: #6b7280;
  cursor: pointer;
  padding: 0;
  transition: color 0.15s;
}

.find-btn:hover { color: #3b82f6; }

.divider { color: #d1d5db; font-size: 12px; }

.auth-switch {
  text-align: center;
  margin-top: 16px;
  font-size: 14px;
  color: #6b7280;
}

.auth-switch a {
  color: #3b82f6;
  font-weight: 600;
  text-decoration: none;
}

.auth-switch a:hover { text-decoration: underline; }

/* 모달 */
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 16px;
}

.modal {
  background: #ffffff;
  border-radius: 20px;
  padding: 32px;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.modal-header h2 {
  font-size: 18px;
  font-weight: 700;
  color: #111827;
}

.modal-close {
  background: none;
  border: none;
  font-size: 16px;
  color: #9ca3af;
  cursor: pointer;
  padding: 4px;
  line-height: 1;
  transition: color 0.15s;
}

.modal-close:hover { color: #374151; }

.modal-desc {
  font-size: 14px;
  color: #6b7280;
  line-height: 1.5;
}

.result-box {
  font-size: 14px;
  color: #059669;
  background: #ecfdf5;
  border: 1px solid #a7f3d0;
  border-radius: 8px;
  padding: 10px 14px;
  text-align: center;
}

.done-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  padding: 8px 0;
}

.done-icon {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: #ecfdf5;
  color: #059669;
  font-size: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.done-wrap h2 {
  font-size: 16px;
  font-weight: 600;
  color: #111827;
  text-align: center;
}
</style>
