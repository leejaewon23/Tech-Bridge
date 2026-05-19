<template>
  <div class="chat-page-container">
    <div class="chat-shell card">
      <!-- ── 좌측: 채팅방 목록 ── -->
      <aside class="rooms-sidebar" :class="{ 'mobile-hidden': activeRoomId && isMobile }">
        <div class="sidebar-header">
          <h2>메시지</h2>
          <div class="sidebar-actions">
            <button class="icon-btn-small" title="새 채팅">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7" />
                <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z" />
              </svg>
            </button>
          </div>
        </div>

        <div class="search-rooms">
          <div class="search-input-wrap">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="11" cy="11" r="8" />
              <path d="m21 21-4.35-4.35" />
            </svg>
            <input type="text" v-model="roomSearchQuery" placeholder="대화 상대 검색..." />
          </div>
        </div>

        <div class="rooms-list" v-if="rooms.length > 0">
          <div 
            v-for="room in filteredRooms" 
            :key="room.id" 
            class="room-item"
            :class="{ 'active': activeRoomId === room.id, 'unread': hasUnread(room) }"
            @click="selectRoom(room.id)"
          >
            <div class="room-avatar">
              <div class="avatar-circle" :style="{ background: getAvatarColor(room) }">
                {{ getRoomInitial(room) }}
              </div>
              <span v-if="isOnline(room)" class="online-indicator"></span>
            </div>
            <div class="room-info">
              <div class="room-top">
                <span class="room-name">{{ getRoomName(room) }}</span>
                <time class="last-time">{{ formatTime(room.last_message_time) }}</time>
              </div>
              <div class="room-bottom">
                <p class="last-msg">{{ room.last_message || '대화 내용이 없습니다.' }}</p>
                <span v-if="room.unread_count" class="unread-badge">{{ room.unread_count }}</span>
              </div>
            </div>
          </div>
        </div>
        
        <div v-else-if="loadingRooms" class="rooms-state">
          <div class="loader-spinner"></div>
          <p>채팅방을 불러오는 중...</p>
        </div>
        
        <div v-else class="rooms-state">
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
          </svg>
          <p>진행 중인 대화가 없습니다.</p>
        </div>
      </aside>

      <!-- ── 우측: 채팅창 ── -->
      <main class="chat-window" :class="{ 'mobile-hidden': !activeRoomId && isMobile }">
        <template v-if="activeRoomId">
          <header class="chat-header">
            <button v-if="isMobile" class="back-btn" @click="activeRoomId = null">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="m15 18-6-6 6-6" />
              </svg>
            </button>
            <div class="active-user-info">
              <div class="avatar-circle small" :style="{ background: getAvatarColor(activeRoom) }">
                {{ getRoomInitial(activeRoom) }}
              </div>
              <div>
                <h3>{{ getRoomName(activeRoom) }}</h3>
                <span class="status">{{ isOnline(activeRoom) ? '현재 활동 중' : '오프라인' }}</span>
              </div>
            </div>
            <div class="header-actions">
              <button class="icon-btn-small">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <circle cx="12" cy="12" r="1" /><circle cx="12" cy="5" r="1" /><circle cx="12" cy="19" r="1" />
                </svg>
              </button>
            </div>
          </header>

          <div class="messages-area" ref="messageContainer">
            <div v-if="loadingMessages" class="messages-state">
              <div class="loader-spinner"></div>
            </div>
            
            <template v-else>
              <div v-for="(msg, idx) in messages" :key="msg.id" class="message-row" :class="{ 'mine': msg.sender_id === currentUserId }">
                <div v-if="shouldShowDate(msg, idx)" class="date-divider">
                  <span>{{ formatDateDivider(msg.created_at) }}</span>
                </div>
                
                <div class="message-bubble-wrap">
                  <div v-if="msg.sender_id !== currentUserId" class="msg-avatar">
                     {{ getRoomInitial(activeRoom) }}
                  </div>
                  <div class="message-content">
                    <div v-if="msg.message_type === 'image'" class="bubble attachment-bubble image-message">
                      <a :href="getFileUrl(msg.file_url)" target="_blank" rel="noopener">
                        <img :src="getFileUrl(msg.file_url)" :alt="msg.file_name || '첨부 이미지'" />
                      </a>
                      <span class="attachment-name">{{ msg.file_name }}</span>
                    </div>
                    <a
                      v-else-if="msg.message_type === 'file'"
                      class="bubble attachment-bubble file-message"
                      :href="getFileUrl(msg.file_url)"
                      target="_blank"
                      rel="noopener"
                    >
                      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                        <path d="M14 2v6h6" />
                      </svg>
                      <span>
                        <strong>{{ msg.file_name || msg.content }}</strong>
                        <small>{{ formatFileSize(msg.file_size) }}</small>
                      </span>
                    </a>
                    <div v-else class="bubble">
                      <p>{{ msg.content }}</p>
                    </div>
                    <time class="msg-time">{{ formatMsgTime(msg.created_at) }}</time>
                  </div>
                </div>
              </div>
            </template>
          </div>

          <footer class="chat-input-area">
            <div class="input-shell">
              <button
                type="button"
                class="attach-btn"
                :disabled="uploadingAttachment"
                @click="openAttachmentPicker"
              >
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="m21.44 11.05-9.19 9.19a6 6 0 0 1-8.49-8.49l9.19-9.19a4 4 0 0 1 5.66 5.66l-9.2 9.19a2 2 0 0 1-2.83-2.83l8.49-8.48" />
                </svg>
              </button>
              <input
                ref="attachmentInputRef"
                class="attachment-input"
                type="file"
                accept=".jpg,.jpeg,.png,.gif,.webp,.pdf,.txt,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.zip"
                @change="handleAttachmentSelected"
              />
              <textarea 
                v-model="newMessage" 
                placeholder="메시지를 입력하세요..." 
                rows="1"
                @keydown.enter="handleMessageKeydown"
                @compositionstart="isComposingMessage = true"
                @compositionend="isComposingMessage = false"
                ref="inputRef"
              ></textarea>
              <button 
                class="send-btn" 
                :disabled="!newMessage.trim()" 
                @click="sendMessage"
              >
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                  <path d="M22 2 11 13" /><path d="m22 2-7 20-4-9-9-4 20-7z" />
                </svg>
              </button>
            </div>
          </footer>
        </template>

        <div v-else class="empty-chat-state">
          <div class="empty-art">
            <div class="art-circle">
               <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2">
                <path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z" />
              </svg>
            </div>
          </div>
          <h2>내 메시지</h2>
          <p>동료 개발자와 대화를 시작해보세요.</p>
          <button class="primary-cta" @click="focusSearch">새 대화 시작하기</button>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import api from '@/api/axios'

const authStore = useAuthStore()
const route = useRoute()
const currentUserId = computed(() => authStore.user?.id)

// 상태 관리
const rooms = ref([])
const activeRoomId = ref(null)
const messages = ref([])
const newMessage = ref('')
const roomSearchQuery = ref('')
const loadingRooms = ref(false)
const loadingMessages = ref(false)
const isComposingMessage = ref(false)
const uploadingAttachment = ref(false)
const onlineUserIds = ref([])
const isMobile = ref(window.innerWidth <= 768)

// DOM 참조
const messageContainer = ref(null)
const inputRef = ref(null)
const attachmentInputRef = ref(null)
const ws = ref(null)

// 계산된 속성
const activeRoom = computed(() => rooms.value.find(r => r.id === activeRoomId.value))
const filteredRooms = computed(() => {
  if (!roomSearchQuery.value) return rooms.value
  const q = roomSearchQuery.value.toLowerCase()
  return rooms.value.filter(r => getRoomName(r).toLowerCase().includes(q))
})

// 로직 메서드
const fetchRooms = async () => {
  loadingRooms.value = true
  try {
    const res = await api.get('/chat/rooms')
    rooms.value = res.data
  } catch (err) {
    console.error('Rooms load failed:', err)
  } finally {
    loadingRooms.value = false
  }
}

const getRouteRoomId = () => {
  const rawRoomId = route.query.room || route.params.roomId
  const initialRoomId = Number(rawRoomId)
  return Number.isInteger(initialRoomId) && initialRoomId > 0 ? initialRoomId : null
}

const selectRouteRoom = async () => {
  const initialRoomId = getRouteRoomId()
  if (initialRoomId) await selectRoom(initialRoomId)
}

const selectRoom = async (roomId) => {
  if (activeRoomId.value === roomId) return
  
  if (ws.value) {
    ws.value.close()
  }
  
  activeRoomId.value = roomId
  onlineUserIds.value = []
  loadingMessages.value = true
  
  try {
    const res = await api.get(`/chat/rooms/${roomId}/messages`)
    messages.value = res.data
    await api.patch(`/chat/rooms/${roomId}/read`)
    
    // 알림 카운트 갱신 (로컬)
    const rIdx = rooms.value.findIndex(r => r.id === roomId)
    if (rIdx !== -1) rooms.value[rIdx].unread_count = 0

    await nextTick()
    scrollToBottom()
    connectWebSocket(roomId)
  } catch (err) {
    console.error('Messages load failed:', err)
  } finally {
    loadingMessages.value = false
  }
}

const connectWebSocket = (roomId) => {
  const token = localStorage.getItem('access_token')
  const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
  // 실제 서버 주소에 맞게 수정 필요 (현재 127.0.0.1:8000 가정)
  ws.value = new WebSocket(`${protocol}//127.0.0.1:8000/chat/ws/${roomId}?token=${token}`)

  ws.value.onmessage = (event) => {
    // 백엔드 broadcast 형식에 따라 파싱 로직 변경 필요
    // 현재 백엔드는 "user_id: text" 문자열을 보내거나 JSON을 보낼 수 있음
    try {
        // 백엔드에서 JSON으로 보낼 경우를 대비
        const data = JSON.parse(event.data)
        if (data.event === 'presence') {
          onlineUserIds.value = data.online_user_ids
          return
        }
        messages.value.push(data)
    } catch {
        // 문자열일 경우 임시 처리
        const raw = event.data
        const colonIdx = raw.indexOf(':')
        const senderId = parseInt(raw.substring(0, colonIdx))
        const text = raw.substring(colonIdx + 2)
        
        messages.value.push({
            id: Date.now(),
            sender_id: senderId,
            content: text,
            message_type: 'text',
            created_at: new Date().toISOString()
        })
    }
    
    nextTick(scrollToBottom)
  }

  ws.value.onerror = (err) => console.error('WS Error:', err)
  ws.value.onclose = () => console.log('WS Closed')
}

const sendMessage = () => {
  if (!newMessage.value.trim() || !ws.value) return
  
  ws.value.send(newMessage.value.trim())
  newMessage.value = ''
  
  if (inputRef.value) {
    inputRef.value.style.height = 'auto'
  }
}

const handleMessageKeydown = (event) => {
  if (event.isComposing || isComposingMessage.value || event.keyCode === 229) return
  event.preventDefault()
  sendMessage()
}

const openAttachmentPicker = () => {
  if (uploadingAttachment.value || !activeRoomId.value) return
  attachmentInputRef.value?.click()
}

const handleAttachmentSelected = async (event) => {
  const file = event.target.files?.[0]
  event.target.value = ''
  if (!file || !activeRoomId.value) return

  const maxBytes = 10 * 1024 * 1024
  if (file.size > maxBytes) {
    alert('첨부파일은 10MB 이하만 업로드할 수 있습니다.')
    return
  }

  const formData = new FormData()
  formData.append('file', file)
  uploadingAttachment.value = true

  try {
    const res = await api.post(`/chat/rooms/${activeRoomId.value}/attachments`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    if (ws.value?.readyState !== WebSocket.OPEN) {
      messages.value.push(res.data)
      await nextTick()
      scrollToBottom()
    }
  } catch (err) {
    console.error('Attachment upload failed:', err)
    alert(err.response?.data?.detail || '첨부파일 전송에 실패했습니다.')
  } finally {
    uploadingAttachment.value = false
  }
}

// 유틸리티
const scrollToBottom = () => {
  if (messageContainer.value) {
    messageContainer.value.scrollTop = messageContainer.value.scrollHeight
  }
}

const getFileUrl = (fileUrl) => {
  if (!fileUrl) return '#'
  if (/^https?:\/\//.test(fileUrl)) return fileUrl
  return `http://127.0.0.1:8000${fileUrl}`
}

const formatFileSize = (size) => {
  if (!size) return ''
  if (size < 1024) return `${size}B`
  if (size < 1024 * 1024) return `${Math.round(size / 1024)}KB`
  return `${(size / 1024 / 1024).toFixed(1)}MB`
}

const getRoomName = (room) => {
  if (!room) return '대화'
  if (room.type === 'group') return room.name || '그룹 채팅'
  
  // 1:1 채팅일 경우 내가 아닌 다른 멤버의 이름을 반환
  const otherMember = room.members?.find(m => m.user_id !== currentUserId.value)
  return otherMember?.user?.username || `사용자 ${room.id}` 
}

const getRoomInitial = (room) => {
  return getRoomName(room).charAt(0)
}

const getAvatarColor = (room) => {
  const colors = ['#835d43', '#312821', '#a68b6a', '#5d4a38']
  const otherMember = room?.members?.find(m => m.user_id !== currentUserId.value)
  return colors[(otherMember?.user_id || 0) % colors.length]
}

const formatTime = (isoStr) => {
  if (!isoStr) return ''
  const date = new Date(isoStr)
  const now = new Date()
  
  // 오늘이면 시간, 아니면 날짜 표시
  if (date.toDateString() === now.toDateString()) {
    return `${date.getHours()}:${String(date.getMinutes()).padStart(2, '0')}`
  }
  return `${date.getMonth() + 1}/${date.getDate()}`
}

const formatMsgTime = (isoStr) => {
    const date = new Date(isoStr)
    const ampm = date.getHours() >= 12 ? '오후' : '오전'
    const hours = date.getHours() % 12 || 12
    return `${ampm} ${hours}:${String(date.getMinutes()).padStart(2, '0')}`
}

const formatDateDivider = (isoStr) => {
    const date = new Date(isoStr)
    return `${date.getFullYear()}년 ${date.getMonth() + 1}월 ${date.getDate()}일`
}

const shouldShowDate = (msg, idx) => {
    if (idx === 0) return true
    const prevMsg = messages.value[idx - 1]
    const currDate = new Date(msg.created_at).toDateString()
    const prevDate = new Date(prevMsg.created_at).toDateString()
    return currDate !== prevDate
}

const hasUnread = (room) => room.unread_count > 0
const isOnline = (room) => {
  const otherMember = room?.members?.find(m => m.user_id !== currentUserId.value)
  return onlineUserIds.value.includes(otherMember?.user_id)
}

const focusSearch = () => {
  // 새 대화는 게시글의 '메시지 보내기' 버튼을 통하는 것이 현재 주요 플로우임을 안내
  alert("게시글 상세 페이지의 '메시지 보내기' 버튼을 통해 새로운 대화를 시작할 수 있습니다.");
}

// 브라우저 리사이즈 대응
const handleResize = () => {
  isMobile.value = window.innerWidth <= 768
}

onMounted(async () => {
  await fetchRooms()
  await selectRouteRoom()
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  if (ws.value) ws.value.close()
  window.removeEventListener('resize', handleResize)
})

// 텍스트 영역 높이 자동 조절
watch(newMessage, () => {
  if (!inputRef.value) return
  inputRef.value.style.height = 'auto'
  inputRef.value.style.height = inputRef.value.scrollHeight + 'px'
})

watch(
  () => [route.query.room, route.params.roomId],
  async () => {
    await selectRouteRoom()
  },
)
</script>

<style scoped>
.chat-page-container {
  max-width: 1200px;
  height: calc(100vh - 120px);
  margin: 20px auto;
  padding: 0 20px;
}

.chat-shell {
  display: flex;
  height: 100%;
  background: white;
  border-radius: 32px;
  overflow: hidden;
  box-shadow: 0 20px 60px -20px rgba(76, 56, 41, 0.15);
  border: 1px solid rgba(196, 142, 102, 0.15);
}

/* ── 사이드바 ── */
.rooms-sidebar {
  width: 360px;
  display: flex;
  flex-direction: column;
  border-right: 1px solid #f0ede9;
  background: #fffcf9;
}

.sidebar-header {
  padding: 24px 24px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.sidebar-header h2 {
  font-size: 1.5rem;
  font-weight: 800;
  color: #312821;
  letter-spacing: -0.03em;
}

.search-rooms {
  padding: 0 24px 20px;
}

.search-input-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 16px;
  background: #f5f0ed;
  border-radius: 14px;
  color: #a68b6a;
}

.search-input-wrap input {
  border: none;
  background: transparent;
  outline: none;
  font-size: 0.95rem;
  width: 100%;
  color: #312821;
}

.rooms-list {
  flex: 1;
  overflow-y: auto;
}

.room-item {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 16px 24px;
  cursor: pointer;
  transition: all 0.2s;
  border-left: 4px solid transparent;
}

.room-item:hover {
  background: #fdfaf7;
}

.room-item.active {
  background: #fdf5f0;
  border-left-color: #835d43;
}

.room-avatar {
  position: relative;
  flex-shrink: 0;
}

.avatar-circle {
  width: 52px;
  height: 52px;
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: 800;
  font-size: 1.2rem;
  box-shadow: 0 8px 16px -4px rgba(0,0,0,0.1);
}

.avatar-circle.small {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  font-size: 1rem;
}

.online-indicator {
  position: absolute;
  bottom: -2px;
  right: -2px;
  width: 14px;
  height: 14px;
  background: #27ae60;
  border: 3px solid #fffcf9;
  border-radius: 50%;
}

.room-info {
  flex: 1;
  min-width: 0;
}

.room-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 4px;
}

.room-name {
  font-weight: 700;
  color: #312821;
  font-size: 1rem;
}

.last-time {
  font-size: 0.75rem;
  color: #a68b6a;
}

.room-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.last-msg {
  font-size: 0.88rem;
  color: #835d43;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 180px;
}

.unread-badge {
  background: #835d43;
  color: white;
  font-size: 0.7rem;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 10px;
}

.room-item.unread .room-name { color: #000; }
.room-item.unread .last-msg { color: #312821; font-weight: 600; }

/* ── 채팅창 ── */
.chat-window {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: white;
}

.chat-header {
  padding: 16px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid #f0ede9;
}

.active-user-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.active-user-info h3 {
  font-size: 1.1rem;
  font-weight: 800;
  color: #312821;
}

.active-user-info .status {
  font-size: 0.78rem;
  color: #27ae60;
  font-weight: 600;
}

.messages-area {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  background: #fafafa;
}

.message-row {
  display: flex;
  flex-direction: column;
  margin-bottom: 4px;
}

.date-divider {
    text-align: center;
    margin: 20px 0;
    position: relative;
}
.date-divider::before {
    content: '';
    position: absolute;
    top: 50%; left: 0; right: 0;
    height: 1px; background: #eee;
    z-index: 1;
}
.date-divider span {
    position: relative;
    z-index: 2;
    background: #fafafa;
    padding: 0 16px;
    font-size: 0.75rem;
    color: #a68b6a;
    font-weight: 600;
}

.message-bubble-wrap {
  display: flex;
  gap: 10px;
  max-width: 80%;
}

.mine .message-bubble-wrap {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.msg-avatar {
    width: 32px; height: 32px;
    border-radius: 10px;
    background: #f0ede9;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.8rem; font-weight: 700; color: #a68b6a;
    flex-shrink: 0;
}

.bubble {
  padding: 12px 16px;
  border-radius: 18px;
  font-size: 0.95rem;
  line-height: 1.5;
  position: relative;
}

.attachment-bubble {
  display: flex;
  gap: 10px;
  text-decoration: none;
}

.image-message {
  flex-direction: column;
  padding: 8px;
  max-width: 280px;
}

.image-message img {
  display: block;
  width: 100%;
  max-height: 260px;
  object-fit: cover;
  border-radius: 12px;
}

.attachment-name {
  padding: 0 4px 2px;
  font-size: 0.8rem;
  font-weight: 600;
  word-break: break-all;
}

.file-message {
  align-items: center;
  min-width: 220px;
  max-width: 320px;
}

.file-message svg {
  flex-shrink: 0;
}

.file-message span {
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.file-message strong {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-size: 0.9rem;
}

.file-message small {
  opacity: 0.72;
  font-size: 0.75rem;
}

.mine .bubble {
  background: #312821;
  color: white;
  border-bottom-right-radius: 4px;
}

.message-row:not(.mine) .bubble {
  background: white;
  color: #312821;
  border-bottom-left-radius: 4px;
  border: 1px solid #f0ede9;
}

.msg-time {
  font-size: 0.7rem;
  color: #a68b6a;
  margin-top: 4px;
  display: block;
}

.mine .msg-time { text-align: right; }

/* ── 입력 영역 ── */
.chat-input-area {
  padding: 20px 24px 30px;
  background: white;
}

.input-shell {
  display: flex;
  align-items: flex-end;
  gap: 12px;
  background: #f8f6f3;
  padding: 8px 12px;
  border-radius: 20px;
  border: 1px solid #f0ede9;
}

.input-shell textarea {
  flex: 1;
  border: none;
  background: transparent;
  outline: none;
  padding: 10px 4px;
  font-family: inherit;
  font-size: 0.95rem;
  max-height: 120px;
  resize: none;
}

.attach-btn, .send-btn {
  width: 42px;
  height: 42px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  border: none;
  transition: all 0.2s;
}

.attach-btn { background: transparent; color: #a68b6a; }
.attach-btn:hover:not(:disabled) { background: #eee; }
.attach-btn:disabled { opacity: 0.45; cursor: not-allowed; }
.attachment-input { display: none; }

.send-btn {
  background: #312821;
  color: white;
}
.send-btn:disabled { opacity: 0.3; cursor: not-allowed; }
.send-btn:hover:not(:disabled) { transform: scale(1.05); background: #000; }

/* ── 상태 표시 ── */
.empty-chat-state {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  color: #a68b6a;
}

.art-circle {
    width: 120px; height: 120px;
    border-radius: 40px;
    background: #fdfaf7;
    display: flex; align-items: center; justify-content: center;
    margin-bottom: 24px;
    color: #ebdccf;
}

.empty-chat-state h2 { color: #312821; margin-bottom: 12px; font-weight: 800; }
.empty-chat-state p { margin-bottom: 30px; }

.loader-spinner {
  width: 24px; height: 24px;
  border: 3px solid #f0ede9;
  border-top-color: #835d43;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }

/* ── 반응형 ── */
@media (max-width: 768px) {
  .chat-page-container { padding: 0; margin: 0; height: calc(100vh - 60px); }
  .chat-shell { border-radius: 0; border: none; }
  .mobile-hidden { display: none !important; }
  .rooms-sidebar { width: 100%; }
}
</style>
