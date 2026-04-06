<template>
  <div class="profile-page">
    <div class="profile-inner">
      <h1 class="page-title">내 프로필</h1>

      <div class="profile-grid">
        <!-- 왼쪽: 프로필 카드 -->
        <div class="profile-card">
          <div class="avatar-section">
            <div class="avatar-wrapper">
              <img
                v-if="avatarPreview || user?.profile_image"
                :src="avatarPreview || `http://localhost:8000/${user.profile_image}`"
                alt="프로필 사진"
                class="avatar-img"
              />
              <div v-else class="avatar-placeholder">
                {{ user?.username?.[0] ?? '유' }}
              </div>
              <label class="avatar-edit-btn" title="사진 변경">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z" />
                  <circle cx="12" cy="13" r="4" />
                </svg>
                <input type="file" accept="image/*" class="hidden-input" @change="onFileChange" />
              </label>
            </div>

            <div v-if="avatarFile" class="avatar-actions">
              <button class="btn-sm-primary" :disabled="avatarUploading" @click="uploadAvatar">
                <span v-if="avatarUploading" class="spinner-sm"></span>
                <span v-else>저장</span>
              </button>
              <button class="btn-sm-ghost" @click="cancelAvatar">취소</button>
            </div>
          </div>

          <div class="profile-info">
            <p class="profile-username">{{ user?.username }}</p>
            <p class="profile-email">{{ user?.email }}</p>
            <p v-if="user?.bio" class="profile-bio">{{ user?.bio }}</p>
            <p v-else class="profile-bio empty">소개가 없어요</p>
            <span class="profile-role" :class="user?.role">{{ user?.role === 'admin' ? '관리자' : '일반 회원' }}</span>
          </div>
        </div>

        <!-- 오른쪽: 설정 섹션들 -->
        <div class="settings-col">

          <!-- 기본 정보 수정 -->
          <section class="settings-section">
            <h2 class="section-title">기본 정보</h2>
            <form @submit.prevent="handleUpdateProfile" class="settings-form">
              <div class="form-group">
                <label>닉네임</label>
                <input v-model="profileForm.username" type="text" placeholder="닉네임을 입력하세요" :class="{ error: profileErrors.username }" />
                <span v-if="profileErrors.username" class="error-msg">{{ profileErrors.username }}</span>
              </div>
              <div class="form-group">
                <label>소개</label>
                <textarea
                  v-model="profileForm.bio"
                  placeholder="간단한 소개를 작성해보세요 (최대 200자)"
                  maxlength="200"
                  rows="3"
                ></textarea>
                <span class="char-count">{{ profileForm.bio?.length ?? 0 }} / 200</span>
              </div>
              <p v-if="profileSuccess" class="success-msg">{{ profileSuccess }}</p>
              <p v-if="profileError" class="error-msg">{{ profileError }}</p>
              <button type="submit" class="btn-save" :disabled="profileLoading">
                <span v-if="profileLoading" class="spinner-sm"></span>
                <span v-else>저장하기</span>
              </button>
            </form>
          </section>

          <!-- 비밀번호 변경 -->
          <section class="settings-section">
            <h2 class="section-title">비밀번호 변경</h2>
            <form @submit.prevent="handleChangePassword" class="settings-form">
              <div class="form-group">
                <label>현재 비밀번호</label>
                <div class="input-wrapper">
                  <input
                    v-model="pwForm.current"
                    :type="showPw.current ? 'text' : 'password'"
                    placeholder="현재 비밀번호를 입력하세요"
                    :class="{ error: pwErrors.current }"
                    autocomplete="current-password"
                  />
                  <button type="button" class="toggle-pw" @click="showPw.current = !showPw.current">
                    <EyeIcon :open="showPw.current" />
                  </button>
                </div>
                <span v-if="pwErrors.current" class="error-msg">{{ pwErrors.current }}</span>
              </div>
              <div class="form-group">
                <label>새 비밀번호</label>
                <div class="input-wrapper">
                  <input
                    v-model="pwForm.newPw"
                    :type="showPw.newPw ? 'text' : 'password'"
                    placeholder="8자 이상 입력하세요"
                    :class="{ error: pwErrors.newPw }"
                    autocomplete="new-password"
                  />
                  <button type="button" class="toggle-pw" @click="showPw.newPw = !showPw.newPw">
                    <EyeIcon :open="showPw.newPw" />
                  </button>
                </div>
                <span v-if="pwErrors.newPw" class="error-msg">{{ pwErrors.newPw }}</span>
              </div>
              <div class="form-group">
                <label>새 비밀번호 확인</label>
                <div class="input-wrapper">
                  <input
                    v-model="pwForm.confirm"
                    :type="showPw.confirm ? 'text' : 'password'"
                    placeholder="새 비밀번호를 다시 입력하세요"
                    :class="{ error: pwErrors.confirm }"
                    autocomplete="new-password"
                  />
                  <button type="button" class="toggle-pw" @click="showPw.confirm = !showPw.confirm">
                    <EyeIcon :open="showPw.confirm" />
                  </button>
                </div>
                <span v-if="pwErrors.confirm" class="error-msg">{{ pwErrors.confirm }}</span>
              </div>
              <p v-if="pwSuccess" class="success-msg">{{ pwSuccess }}</p>
              <p v-if="pwError" class="error-msg">{{ pwError }}</p>
              <button type="submit" class="btn-save" :disabled="pwLoading">
                <span v-if="pwLoading" class="spinner-sm"></span>
                <span v-else>비밀번호 변경</span>
              </button>
            </form>
          </section>

        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/api/axios'

const router = useRouter()
const authStore = useAuthStore()
const user = computed(() => authStore.user)

// 로그인 안 된 경우 리다이렉트
onMounted(() => {
  if (!authStore.isLoggedIn) { router.push('/login'); return }
  profileForm.username = user.value?.username ?? ''
  profileForm.bio = user.value?.bio ?? ''
})

// ── 아바타
const avatarFile = ref(null)
const avatarPreview = ref(null)
const avatarUploading = ref(false)

function onFileChange(e) {
  const file = e.target.files[0]
  if (!file) return
  avatarFile.value = file
  avatarPreview.value = URL.createObjectURL(file)
}

function cancelAvatar() {
  avatarFile.value = null
  avatarPreview.value = null
}

async function uploadAvatar() {
  if (!avatarFile.value) return
  avatarUploading.value = true
  try {
    const formData = new FormData()
    formData.append('file', avatarFile.value)
    const token = authStore.token
    const { data } = await api.post(`/auth/profile/image?token=${token}`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    authStore.user = data
    avatarFile.value = null
    avatarPreview.value = null
  } catch (err) {
    alert(err.response?.data?.detail || '이미지 업로드에 실패했습니다')
  } finally {
    avatarUploading.value = false
  }
}

// ── 기본 정보 수정
const profileForm = reactive({ username: '', bio: '' })
const profileErrors = reactive({ username: '' })
const profileLoading = ref(false)
const profileSuccess = ref('')
const profileError = ref('')

async function handleUpdateProfile() {
  profileErrors.username = ''
  profileSuccess.value = ''
  profileError.value = ''

  if (!profileForm.username.trim()) {
    profileErrors.username = '닉네임을 입력해주세요'
    return
  }
  if (profileForm.username.length < 2) {
    profileErrors.username = '닉네임은 2자 이상이어야 합니다'
    return
  }

  profileLoading.value = true
  try {
    const token = authStore.token
    const { data } = await api.patch(`/auth/profile?token=${token}`, {
      username: profileForm.username,
      bio: profileForm.bio,
    })
    authStore.user = data
    profileSuccess.value = '프로필이 저장되었습니다'
  } catch (err) {
    profileError.value = err.response?.data?.detail || '저장에 실패했습니다'
  } finally {
    profileLoading.value = false
  }
}

// ── 비밀번호 변경
const pwForm = reactive({ current: '', newPw: '', confirm: '' })
const pwErrors = reactive({ current: '', newPw: '', confirm: '' })
const showPw = reactive({ current: false, newPw: false, confirm: false })
const pwLoading = ref(false)
const pwSuccess = ref('')
const pwError = ref('')

async function handleChangePassword() {
  pwErrors.current = ''
  pwErrors.newPw = ''
  pwErrors.confirm = ''
  pwSuccess.value = ''
  pwError.value = ''

  let valid = true
  if (!pwForm.current) { pwErrors.current = '현재 비밀번호를 입력해주세요'; valid = false }
  if (!pwForm.newPw || pwForm.newPw.length < 8) { pwErrors.newPw = '새 비밀번호는 8자 이상이어야 합니다'; valid = false }
  if (pwForm.newPw !== pwForm.confirm) { pwErrors.confirm = '비밀번호가 일치하지 않습니다'; valid = false }
  if (!valid) return

  pwLoading.value = true
  try {
    const token = authStore.token
    await api.patch(`/auth/change-password?token=${token}`, {
      current_password: pwForm.current,
      new_password: pwForm.newPw,
    })
    pwSuccess.value = '비밀번호가 성공적으로 변경되었습니다'
    pwForm.current = ''
    pwForm.newPw = ''
    pwForm.confirm = ''
  } catch (err) {
    pwError.value = err.response?.data?.detail || '비밀번호 변경에 실패했습니다'
  } finally {
    pwLoading.value = false
  }
}
</script>

<!-- EyeIcon 인라인 컴포넌트 -->
<script>
const EyeIcon = {
  props: ['open'],
  template: `
    <svg v-if="!open" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
      <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>
    </svg>
    <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
      <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"/><path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68"/><path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61"/><line x1="2" x2="22" y1="2" y2="22"/>
    </svg>
  `
}
export default { components: { EyeIcon } }
</script>

<style scoped>
.profile-page {
  min-height: calc(100vh - 64px);
  background: #f9fafb;
  padding: 48px 24px 80px;
}

.profile-inner {
  max-width: 900px;
  margin: 0 auto;
}

.page-title {
  font-size: 24px;
  font-weight: 800;
  color: #111827;
  margin-bottom: 32px;
}

.profile-grid {
  display: grid;
  grid-template-columns: 260px 1fr;
  gap: 28px;
  align-items: start;
}

/* 프로필 카드 */
.profile-card {
  background: #ffffff;
  border-radius: 16px;
  border: 1px solid #e5e7eb;
  padding: 28px 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  position: sticky;
  top: 88px;
}

.avatar-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.avatar-wrapper {
  position: relative;
  width: 96px;
  height: 96px;
}

.avatar-img {
  width: 96px;
  height: 96px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #e5e7eb;
}

.avatar-placeholder {
  width: 96px;
  height: 96px;
  border-radius: 50%;
  background: linear-gradient(135deg, #dbeafe, #e0e7ff);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 36px;
  font-weight: 700;
  color: #4338ca;
  border: 3px solid #e5e7eb;
}

.avatar-edit-btn {
  position: absolute;
  bottom: 0;
  right: 0;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: #3b82f6;
  color: #ffffff;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  border: 2px solid #ffffff;
  transition: background 0.15s;
}

.avatar-edit-btn:hover { background: #2563eb; }

.hidden-input { display: none; }

.avatar-actions {
  display: flex;
  gap: 8px;
}

.btn-sm-primary {
  padding: 6px 14px;
  background: #3b82f6;
  color: #fff;
  border: none;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 4px;
  transition: background 0.15s;
}

.btn-sm-primary:hover:not(:disabled) { background: #2563eb; }
.btn-sm-primary:disabled { opacity: 0.6; cursor: not-allowed; }

.btn-sm-ghost {
  padding: 6px 14px;
  background: transparent;
  color: #6b7280;
  border: 1.5px solid #e5e7eb;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.15s;
}

.btn-sm-ghost:hover { border-color: #9ca3af; color: #374151; }

.profile-info {
  text-align: center;
  width: 100%;
}

.profile-username {
  font-size: 18px;
  font-weight: 700;
  color: #111827;
  margin-bottom: 4px;
}

.profile-email {
  font-size: 13px;
  color: #9ca3af;
  margin-bottom: 10px;
}

.profile-bio {
  font-size: 13px;
  color: #4b5563;
  line-height: 1.5;
  margin-bottom: 12px;
}

.profile-bio.empty { color: #d1d5db; }

.profile-role {
  display: inline-block;
  font-size: 11px;
  font-weight: 600;
  padding: 3px 10px;
  border-radius: 20px;
  background: #e0e7ff;
  color: #4338ca;
}

.profile-role.admin {
  background: #fef3c7;
  color: #d97706;
}

/* 설정 컬럼 */
.settings-col {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.settings-section {
  background: #ffffff;
  border-radius: 16px;
  border: 1px solid #e5e7eb;
  padding: 28px;
}

.section-title {
  font-size: 16px;
  font-weight: 700;
  color: #111827;
  margin-bottom: 20px;
  padding-bottom: 14px;
  border-bottom: 1px solid #f3f4f6;
}

.settings-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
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
  height: 44px;
  padding: 0 14px;
  border: 1.5px solid #e5e7eb;
  border-radius: 10px;
  font-size: 15px;
  color: #111827;
  outline: none;
  transition: border-color 0.15s;
}

.form-group input:focus {
  border-color: #6366f1;
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
}

.form-group input.error { border-color: #ef4444; }

.form-group textarea {
  padding: 12px 14px;
  border: 1.5px solid #e5e7eb;
  border-radius: 10px;
  font-size: 14px;
  color: #111827;
  outline: none;
  resize: vertical;
  font-family: inherit;
  transition: border-color 0.15s;
  line-height: 1.5;
}

.form-group textarea:focus {
  border-color: #6366f1;
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
}

.char-count {
  font-size: 11px;
  color: #9ca3af;
  text-align: right;
}

.input-wrapper { position: relative; }

.input-wrapper input { padding-right: 44px; }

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

.success-msg {
  font-size: 13px;
  color: #059669;
  background: #ecfdf5;
  border: 1px solid #a7f3d0;
  border-radius: 8px;
  padding: 10px 14px;
  text-align: center;
}

.btn-save {
  height: 46px;
  background: #3b82f6;
  color: #ffffff;
  border: none;
  border-radius: 10px;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.15s;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  align-self: flex-start;
  padding: 0 24px;
}

.btn-save:hover:not(:disabled) { background: #2563eb; }
.btn-save:disabled { opacity: 0.6; cursor: not-allowed; }

.spinner-sm {
  width: 16px;
  height: 16px;
  border: 2px solid rgba(255, 255, 255, 0.4);
  border-top-color: #ffffff;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }

@media (max-width: 700px) {
  .profile-grid {
    grid-template-columns: 1fr;
  }
  .profile-card {
    position: static;
  }
}
</style>
