<template>
  <div class="chat-widget-container">
    <!-- Floating Button -->
    <button class="chat-toggle-btn" @click="toggleChat" :class="{ 'active': isOpen }">
      <span v-if="!isOpen">💬</span>
      <span v-else>✖</span>
    </button>

    <!-- Chat Window -->
    <div v-if="isOpen" class="chat-window">
      <div class="chat-header">
        <h3>AI FAQ 챗봇</h3>
        <p>무엇이든 물어보세요!</p>
      </div>
      
      <div class="chat-messages" ref="messageContainer">
        <div v-for="(msg, index) in messages" :key="index" :class="['message', msg.type]">
          <div class="message-content">
            {{ msg.text }}
          </div>
        </div>
        <div v-if="isLoading" class="message bot">
          <div class="message-content typing">
            입력 중...
          </div>
        </div>
      </div>

      <div class="chat-input-area">
        <input 
          v-model="userInput" 
          @keyup.enter="sendMessage" 
          placeholder="질문을 입력하세요..." 
          :disabled="isLoading"
        />
        <button @click="sendMessage" :disabled="isLoading || !userInput.trim()">
          전송
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, watch } from 'vue'
import axios from '@/api/axios'

const isOpen = ref(false)
const userInput = ref('')
const isLoading = ref(false)
const messageContainer = ref(null)

const messages = ref([
  { type: 'bot', text: '안녕하세요! MJC 커리어 플랫폼 AI 도우미입니다. 무엇을 도와드릴까요?' }
])

const toggleChat = () => {
  isOpen.value = !isOpen.value
}

const scrollToBottom = async () => {
  await nextTick()
  if (messageContainer.value) {
    messageContainer.value.scrollTop = messageContainer.value.scrollHeight
  }
}

watch(messages, () => {
  scrollToBottom()
}, { deep: true })

const sendMessage = async () => {
  if (!userInput.value.trim() || isLoading.value) return

  const userText = userInput.value
  messages.value.push({ type: 'user', text: userText })
  userInput.value = ''
  isLoading.value = true

  try {
    const response = await axios.post('/faq/ask', { query: userText })
    messages.value.push({ 
      type: 'bot', 
      text: response.data.answer 
    })
  } catch (error) {
    console.error('FAQ Error:', error)
    messages.value.push({ 
      type: 'bot', 
      text: '죄송합니다. 관련 답변을 찾지 못했습니다. 다른 질문을 입력해 주시겠어요?' 
    })
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
.chat-widget-container {
  position: fixed;
  bottom: 30px;
  right: 30px;
  z-index: 9999;
  font-family: 'Pretendard', sans-serif;
}

.chat-toggle-btn {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: linear-gradient(135deg, #c6926d, #8f7156);
  color: white;
  border: none;
  cursor: pointer;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.chat-toggle-btn:hover {
  transform: scale(1.1);
}

.chat-toggle-btn.active {
  background: #333;
}

.chat-window {
  position: absolute;
  bottom: 80px;
  right: 0;
  width: 350px;
  height: 500px;
  background: #ffffff;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  animation: slideUp 0.3s ease;
}

@keyframes slideUp {
  from { transform: translateY(20px); opacity: 0; }
  to { transform: translateY(0); opacity: 1; }
}

.chat-header {
  padding: 20px;
  background: #0b1324;
  color: white;
}

.chat-header h3 {
  margin: 0;
  font-size: 1.1rem;
}

.chat-header p {
  margin: 5px 0 0;
  font-size: 0.8rem;
  opacity: 0.8;
}

.chat-messages {
  flex: 1;
  padding: 20px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 15px;
  background: #f8fafc;
}

.message {
  max-width: 80%;
}

.message-content {
  padding: 10px 15px;
  border-radius: 15px;
  font-size: 0.9rem;
  line-height: 1.5;
}

.message.user {
  align-self: flex-end;
}

.message.user .message-content {
  background: #c6926d;
  color: white;
  border-bottom-right-radius: 2px;
}

.message.bot {
  align-self: flex-start;
}

.message.bot .message-content {
  background: white;
  color: #333;
  border: 1px solid #e2e8f0;
  border-bottom-left-radius: 2px;
}

.typing {
  font-style: italic;
  color: #94a3b8;
}

.chat-input-area {
  padding: 15px;
  display: flex;
  gap: 10px;
  border-top: 1px solid #e2e8f0;
}

.chat-input-area input {
  flex: 1;
  padding: 10px;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  outline: none;
}

.chat-input-area button {
  padding: 0 15px;
  background: #0b1324;
  color: white;
  border: none;
  border-radius: 10px;
  cursor: pointer;
}

.chat-input-area button:disabled {
  background: #94a3b8;
  cursor: not-allowed;
}
</style>
