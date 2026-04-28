import { ref } from 'vue'

export function useChat(systemPrompt = '') {
    const messages = ref([])
    const isLoading = ref(false)
    const error = ref(null)

    async function sendMessage(userInput) {
        if (!userInput.trim()) return

        // 사용자 메시지 추가
        messages.value.push({ role: 'user', content: userInput })
        isLoading.value = true
        error.value = null

        // AI 응답 placeholder
        const assistantMsg = { role: 'assistant', content: '' }
        messages.value.push(assistantMsg)

        try {
            const response = await fetch('http://127.0.0.1:8000/api/chat/stream', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                // useChat.js 내의 body 부분 수정
                body: JSON.stringify({
                    // .map()을 사용하여 순수한 자바스크립트 객체 배열로 복사
                    messages: messages.value.slice(0, -1).map(m => ({
                        role: m.role,
                        content: m.content
                    })),
                    system_prompt: systemPrompt,
                }),
            })

            const reader = response.body.getReader()
            const decoder = new TextDecoder()

            while (true) {
                const { done, value } = await reader.read()
                if (done) break

                const chunk = decoder.decode(value)
                const lines = chunk.split('\n').filter(line => line.startsWith('data: '))

                for (const line of lines) {
                    const data = line.slice(6)
                    if (data === '[DONE]') break
                    try {
                        const parsed = JSON.parse(data)
                        // 마지막 메시지(assistant)에 텍스트 누적
                        messages.value[messages.value.length - 1].content += parsed.text
                    } catch { }
                }
            }
        } catch (e) {
            error.value = '응답을 불러오는데 실패했습니다.'
            messages.value.pop() // placeholder 제거
        } finally {
            isLoading.value = false
        }
    }

    function clearMessages() {
        messages.value = []
    }

    return { messages, isLoading, error, sendMessage, clearMessages }
}