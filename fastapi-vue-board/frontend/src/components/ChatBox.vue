<template>
    <div class="chat-container">
        <!-- 메시지 목록 -->
        <div class="messages" ref="messagesEl">
            <div v-for="(msg, i) in messages" :key="i" :class="['message', msg.role]">
                <span class="role-label">{{ msg.role === 'user' ? '나' : 'AI' }}</span>
                <p class="content">{{ msg.content }}</p>
            </div>
            <div v-if="isLoading && !messages.at(-1)?.content" class="message assistant">
                <span class="typing">●●●</span>
            </div>
        </div>

        <!-- 에러 표시 -->
        <p v-if="error" class="error">{{ error }}</p>

        <!-- 입력창 -->
        <div class="input-area">
            <textarea v-model="input" placeholder="질문을 입력하세요..." rows="2" @keydown.enter.exact.prevent="submit" />
            <button @click="submit" :disabled="isLoading">
                {{ isLoading ? '...' : '전송' }}
            </button>
        </div>
    </div>
</template>

<script setup>
import { ref, watch, nextTick } from 'vue'
import { useChat } from '@/composables/useChat'

const props = defineProps({
    systemPrompt: { type: String, default: '친절한 AI 어시스턴트입니다.' }
})

const { messages, isLoading, error, sendMessage } = useChat(props.systemPrompt)
const input = ref('')
const messagesEl = ref(null)

async function submit() {
    if (!input.value.trim() || isLoading.value) return
    const text = input.value
    input.value = ''
    await sendMessage(text)
}

// 새 메시지마다 스크롤 하단으로
watch(messages, async () => {
    await nextTick()
    if (messagesEl.value) {
        messagesEl.value.scrollTop = messagesEl.value.scrollHeight
    }
}, { deep: true })
</script>

<style scoped>
.chat-container {
    display: flex;
    flex-direction: column;
    height: 500px;
    border: 1px solid #ddd;
    border-radius: 12px;
    overflow: hidden;
}

.messages {
    flex: 1;
    overflow-y: auto;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.message {
    max-width: 75%;
    padding: 10px 14px;
    border-radius: 10px;
}

.message.user {
    align-self: flex-end;
    background: #4f46e5;
    color: white;
}

.message.assistant {
    align-self: flex-start;
    background: #f3f4f6;
}

.role-label {
    font-size: 11px;
    font-weight: bold;
    opacity: 0.6;
    display: block;
    margin-bottom: 4px;
}

.input-area {
    display: flex;
    gap: 8px;
    padding: 12px;
    border-top: 1px solid #eee;
}

textarea {
    flex: 1;
    padding: 8px;
    border: 1px solid #ddd;
    border-radius: 8px;
    resize: none;
}

button {
    padding: 8px 16px;
    background: #4f46e5;
    color: white;
    border: none;
    border-radius: 8px;
    cursor: pointer;
}

button:disabled {
    opacity: 0.5;
}

.error {
    color: red;
    font-size: 13px;
    padding: 0 12px;
}

.typing {
    font-size: 20px;
    animation: pulse 1s infinite;
}

@keyframes pulse {

    0%,
    100% {
        opacity: 0.3
    }

    50% {
        opacity: 1
    }
}
</style>