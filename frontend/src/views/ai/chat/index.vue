<template>
  <div class="chat-page">
    <div class="chat-container">
      <div class="chat-header">
        <h1>个人本地面试助手</h1>
      </div>
      
      <div class="model-selector" v-if="!sessionInitialized">
        <label for="model">选择模型: </label>
        <select id="model" v-model="selectedModel">
          <option v-for="model in availableModels" :key="model" :value="model">{{ model }}</option>
        </select>
        <button @click="initializeSession" :disabled="initializing">{{ initializing ? '初始化中...' : '初始化会话' }}</button>
      </div>
      
      <div class="status" v-if="!sessionInitialized && !initializing">
        请先选择模型并初始化会话
      </div>
      
      <div class="chat-messages" v-if="sessionInitialized" ref="messagesContainer">
        <div v-for="(message, index) in messages" :key="index" 
             :class="getMessageClass(message)">
          <strong>{{ getMessageRole(message) }}:</strong>
          <div v-if="message.type === 'tool'" class="tool-call-content">{{ formatToolCall(message.content) }}</div>
          <div v-else>{{ message.content }}</div>
        </div>
      </div>
      
      <div class="chat-input" v-if="sessionInitialized">
        <input v-model="inputMessage" 
               @keyup.enter="sendMessage" 
               placeholder="输入消息..." 
               :disabled="sending || recording">
        <button @click="sendMessage" :disabled="sending || !inputMessage || recording">
          {{ sending ? '发送中...' : '发送' }}
        </button>
        <button @click="toggleRecording" :disabled="sending">
          {{ recording ? '停止录音' : '语音输入' }}
        </button>
        <button @click="resetSession" class="reset-btn">
          重置
        </button>
      </div>
      
      <div v-if="sessionInitialized">
        <canvas ref="audioVisualizer" class="audio-visualizer"></canvas>
        <div class="status" v-if="recordingStatus">
          {{ recordingStatus }}
        </div>
        <div class="transcript" v-if="currentTranscript">
          <strong>语音转文字结果:</strong>
          <div>{{ currentTranscript }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted, onUnmounted } from 'vue'

const availableModels = ref([])
const selectedModel = ref('API_custom_model')
const sessionInitialized = ref(false)
const initializing = ref(false)
const sending = ref(false)
const inputMessage = ref('')
const messages = ref([])
const sessionId = ref('session_' + Date.now())
const websocket = ref(null)
const messagesContainer = ref(null)

const recording = ref(false)
const recordingStatus = ref('')
const currentTranscript = ref('')
const audioVisualizer = ref(null)

let mediaRecorder = null
let audioChunks = []
let audioContext = null
let analyser = null
let dataArray = null
let source = null
let audioStream = null

const currentAssistantTextBuffer = ref('')

const flushTextBuffer = () => {
  if (currentAssistantTextBuffer.value) {
    messages.value.push({
      role: 'assistant',
      type: 'text',
      content: currentAssistantTextBuffer.value
    })
    currentAssistantTextBuffer.value = ''
  }
}

const getMessageClass = (message) => {
  switch (message.role) {
    case 'user':
      return 'message user-message'
    case 'assistant':
      if (message.type === 'tool') {
        return 'message tool-message'
      } else if (message.type === 'tool_response') {
        return 'message tool-response-message'
      } else {
        return 'message assistant-message'
      }
    default:
      return 'message assistant-message'
  }
}

const getMessageRole = (message) => {
  switch (message.role) {
    case 'user':
      return '你'
    case 'assistant':
      if (message.type === 'tool') {
        return '工具调用'
      } else if (message.type === 'tool_response') {
        return '工具响应'
      } else {
        return '助手'
      }
    default:
      return '助手'
  }
}

const formatToolCall = (content) => {
  console.log("[DEBUG] formatToolCall input content:", content)
  try {
    const toolData = JSON.parse(content)
    console.log("[DEBUG] formatToolCall parsed toolData:", toolData)
    
    if (toolData && toolData.tool_name) {
      return `工具名称: ${toolData.tool_name}\n输入: ${JSON.stringify(toolData.tool_input, null, 2)}`
    } else if (toolData && toolData.name) {
      return `工具名称: ${toolData.name}\n输入: ${JSON.stringify(toolData.input, null, 2)}`
    }
    return JSON.stringify(toolData, null, 2)
  } catch (e) {
    console.error("[DEBUG] formatToolCall JSON parse error:", e, "Original content that failed to parse:", content)
    return content
  }
}

const fetchModels = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/v1/ai/models')
    const data = await response.json()
    availableModels.value = data.models
    if (data.models.length > 0) {
      selectedModel.value = data.models.includes('API_custom_model') ? 'API_custom_model' : data.models[0]
    }
  } catch (error) {
    console.error('获取模型列表失败:', error)
  }
}

const initializeSession = async () => {
  if (!selectedModel.value) return
  
  initializing.value = true
  try {
    const response = await fetch('http://localhost:8000/api/v1/ai/initialize', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        model: selectedModel.value,
        timeout_seconds: 120,
        recursion_limit: 100,
        session_id: sessionId.value
      })
    })
    
    if (response.ok) {
      sessionInitialized.value = true
      connectWebSocket()
    } else {
      console.error('会话初始化失败')
    }
  } catch (error) {
    console.error('会话初始化错误:', error)
  } finally {
    initializing.value = false
  }
}

const connectWebSocket = () => {
  const wsUrl = `ws://localhost:8000/api/v1/ai/ws/chat/${sessionId.value}`
  websocket.value = new WebSocket(wsUrl)
  
  websocket.value.onopen = () => {
    console.log('WebSocket连接已建立')
  }

  websocket.value.onmessage = (event) => {
    const data = JSON.parse(event.data)
    console.log("[DEBUG] 收到WebSocket消息:", data)
    
    switch (data.type) {
      case 'text':
        const isFinal = data.is_final || false
        currentAssistantTextBuffer.value += data.content

        if (isFinal) {
          flushTextBuffer()
        }
        scrollToBottom()
        break
      
      case 'tool':
        flushTextBuffer()
        messages.value.push({
          role: 'assistant',
          type: 'tool',
          content: data.content
        })
        scrollToBottom()
        break
        
      case 'tool_response':
        flushTextBuffer()
        messages.value.push({
          role: 'assistant',
          type: 'tool_response',
          content: data.content
        })
        scrollToBottom()
        break
      
      case 'complete':
        flushTextBuffer()
        sending.value = false
        scrollToBottom()
        break
        
      case 'error':
        flushTextBuffer()
        messages.value.push({
          role: 'assistant',
          type: 'error',
          content: `错误: ${data.content}`
        })
        sending.value = false
        scrollToBottom()
        break
        
      case 'reset_complete':
        messages.value = []
        break
    }
  }

  websocket.value.onclose = () => {
    console.log('WebSocket连接已关闭')
  }
  
  websocket.value.onerror = (error) => {
    console.error('WebSocket错误:', error)
  }
}

const sendMessage = () => {
  if (!inputMessage.value.trim() || sending.value) return
  
  messages.value.push({
    role: 'user',
    type: 'text',
    content: inputMessage.value
  })
  
  currentAssistantTextBuffer.value = ''

  if (websocket.value && websocket.value.readyState === WebSocket.OPEN) {
    websocket.value.send(JSON.stringify({
      type: 'chat',
      content: inputMessage.value
    }))
    
    sending.value = true
    inputMessage.value = ''
    scrollToBottom()
  }
}

const resetSession = () => {
  if (websocket.value && websocket.value.readyState === WebSocket.OPEN) {
    websocket.value.send(JSON.stringify({
      type: 'reset'
    }))
  }
}

const scrollToBottom = () => {
  nextTick(() => {
    if (messagesContainer.value) {
      messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
    }
  })
}

const toggleRecording = async () => {
  if (recording.value) {
    await stopRecording()
  } else {
    await startRecording()
  }
}

const startRecording = async () => {
  try {
    audioStream = await navigator.mediaDevices.getUserMedia({ 
      audio: {
        sampleRate: 16000,
        channelCount: 1,
        sampleSize: 16,
        echoCancellation: true,
        noiseSuppression: true
      } 
    })
    
    recordingStatus.value = '麦克风权限获取成功，准备录音...'
    
    setupVisualizer(audioStream)
    
    mediaRecorder = new MediaRecorder(audioStream)
    
    audioChunks = []
    
    mediaRecorder.ondataavailable = (event) => {
      if (event.data.size > 0) {
        audioChunks.push(event.data)
      }
    }
    
    mediaRecorder.onstop = async () => {
      const recordedBlob = new Blob(audioChunks, { type: mediaRecorder.mimeType })
      const wavBlob = await convertToWav(recordedBlob)
      await sendAudioToBackend(wavBlob)
    }
    
    mediaRecorder.start()
    recording.value = true
    
    recordingStatus.value = '正在录音...'
    if (audioVisualizer.value) {
      audioVisualizer.value.classList.add('active')
    }
    
  } catch (error) {
    console.error('获取麦克风权限失败:', error)
    recordingStatus.value = '获取麦克风权限失败，请检查浏览器设置'
  }
}

const stopRecording = async () => {
  if (!recording.value || !mediaRecorder) return
  
  mediaRecorder.stop()
  recording.value = false
  
  if (audioStream) {
    audioStream.getTracks().forEach(track => track.stop())
  }
  
  recordingStatus.value = '正在处理音频...'
  if (audioVisualizer.value) {
    audioVisualizer.value.classList.remove('active')
  }
  
  if (audioContext) {
    audioContext.close()
  }
}

const setupVisualizer = (stream) => {
  if (!audioVisualizer.value) return
  
  audioContext = new (window.AudioContext || window.webkitAudioContext)()
  analyser = audioContext.createAnalyser()
  analyser.fftSize = 256
  
  const bufferLength = analyser.frequencyBinCount
  dataArray = new Uint8Array(bufferLength)
  
  source = audioContext.createMediaStreamSource(stream)
  source.connect(analyser)
  
  audioVisualizer.value.width = audioVisualizer.value.offsetWidth
  audioVisualizer.value.height = audioVisualizer.value.offsetHeight
  
  drawVisualizer()
}

const drawVisualizer = () => {
  if (!audioVisualizer.value || !analyser) return
  
  const canvas = audioVisualizer.value
  const ctx = canvas.getContext('2d')
  
  const draw = () => {
    requestAnimationFrame(draw)
    
    analyser.getByteFrequencyData(dataArray)
    
    ctx.fillStyle = '#e0e0e0'
    ctx.fillRect(0, 0, canvas.width, canvas.height)
    
    const barWidth = (canvas.width / dataArray.length) * 2.5
    let x = 0
    
    for (let i = 0; i < dataArray.length; i++) {
      const barHeight = (dataArray[i] / 255) * canvas.height
      
      ctx.fillStyle = '#667eea'
      ctx.fillRect(x, canvas.height - barHeight, barWidth, barHeight)
      
      x += barWidth + 1
    }
  }
  draw()
}

const sendAudioToBackend = async (audioBlob) => {
  try {
    const formData = new FormData()
    formData.append('audio', audioBlob, 'recording.wav')
    formData.append('conversation_id', sessionId.value)
    
    const response = await fetch('http://localhost:8000/api/v1/ai/process_audio', {
      method: 'POST',
      body: formData,
      mode: 'cors',
      cache: 'no-cache'
    })
    
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}))
      console.error('后端处理失败:', errorData)
      throw new Error(`后端处理失败: ${JSON.stringify(errorData)}`)
    }
    
    const result = await response.json()
    console.log('后端响应结果:', result)
    
    currentTranscript.value = result.transcript
    recordingStatus.value = '处理完成'
    
    messages.value.push({
      role: 'user',
      type: 'text',
      content: result.optimized_text || result.transcript
    })
    
    messages.value.push({
      role: 'assistant',
      type: 'text',
      content: result.response
    })
    
    scrollToBottom()
    
  } catch (error) {
    console.error('发送音频失败:', error)
    recordingStatus.value = '发送音频失败，请检查网络连接'
  } finally {
    recordingStatus.value = ''
  }
}

const writeString = (view, offset, string) => {
  for (let i = 0; i < string.length; i++) {
    view.setUint8(offset + i, string.charCodeAt(i))
  }
}

const convertToWav = async (blob) => {
  try {
    const audioCtx = new (window.AudioContext || window.webkitAudioContext)({
      sampleRate: 16000,
      latencyHint: 'playback'
    })
    
    const arrayBuffer = await blob.arrayBuffer()
    const audioBuffer = await audioCtx.decodeAudioData(arrayBuffer)
    
    const channelData = audioBuffer.getChannelData(0)
    
    if (audioBuffer.numberOfChannels > 1) {
      const tempChannelData = new Float32Array(channelData.length)
      for (let i = 0; i < audioBuffer.numberOfChannels; i++) {
        const channel = audioBuffer.getChannelData(i)
        for (let j = 0; j < channel.length; j++) {
          tempChannelData[j] += channel[j] / audioBuffer.numberOfChannels
        }
      }
      channelData.set(tempChannelData)
    }
    
    const pcmData = new Int16Array(channelData.length)
    for (let i = 0; i < channelData.length; i++) {
      const sample = Math.max(-1, Math.min(1, channelData[i]))
      pcmData[i] = sample < 0 ? sample * 0x8000 : sample * 0x7FFF
    }
    
    const wavBuffer = new ArrayBuffer(44 + pcmData.length * 2)
    const view = new DataView(wavBuffer)
    
    writeString(view, 0, 'RIFF')
    view.setUint32(4, 36 + pcmData.length * 2, true)
    writeString(view, 8, 'WAVE')
    
    writeString(view, 12, 'fmt ')
    view.setUint32(16, 16, true)
    view.setUint16(20, 1, true)
    view.setUint16(22, 1, true)
    view.setUint32(24, 16000, true)
    view.setUint32(28, 16000 * 2, true)
    view.setUint16(32, 2, true)
    view.setUint16(34, 16, true)
    
    writeString(view, 36, 'data')
    view.setUint32(40, pcmData.length * 2, true)
    
    for (let i = 0; i < pcmData.length; i++) {
      view.setInt16(44 + i * 2, pcmData[i], true)
    }
    
    audioCtx.close()
    
    return new Blob([wavBuffer], { type: 'audio/wav' })
    
  } catch (error) {
    console.error('音频转换失败:', error)
    if (blob.type === 'audio/wav') {
      return blob
    }
    return new Blob([], { type: 'audio/wav' })
  }
}

onMounted(() => {
  fetchModels()
})

onUnmounted(() => {
  if (websocket.value) {
    websocket.value.close()
  }
  if (audioStream) {
    audioStream.getTracks().forEach(track => track.stop())
  }
  if (audioContext) {
    audioContext.close()
  }
})
</script>

<style scoped lang="scss">
.chat-page {
  min-height: 100vh;
  padding: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.chat-container {
  max-width: 900px;
  margin: 0 auto;
  background-color: white;
  border-radius: 16px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
  overflow: hidden;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  
  &:hover {
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.25);
  }
}

.chat-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 25px;
  text-align: center;
  position: relative;
  overflow: hidden;
  
  &::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    animation: shimmer 3s infinite;
  }
  
  h1 {
    font-size: 1.8em;
    font-weight: 600;
    margin: 0;
    position: relative;
    z-index: 1;
  }
}

@keyframes shimmer {
  100% {
    left: 100%;
  }
}

.chat-messages {
  height: 600px;
  overflow-y: auto;
  padding: 20px;
  background-color: #fafafa;
  
  &::-webkit-scrollbar {
    width: 6px;
  }
  
  &::-webkit-scrollbar-track {
    background: #f1f1f1;
    border-radius: 3px;
  }
  
  &::-webkit-scrollbar-thumb {
    background: #c1c1c1;
    border-radius: 3px;
  }
  
  &::-webkit-scrollbar-thumb:hover {
    background: #a8a8a8;
  }
}

.message {
  margin-bottom: 18px;
  padding: 12px 16px;
  border-radius: 18px;
  position: relative;
  animation: slideIn 0.3s ease;
  line-height: 1.5;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.user-message {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  margin-left: 25%;
  border-bottom-right-radius: 4px;
  box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3);
}

.assistant-message {
  background-color: white;
  color: #333;
  margin-right: 25%;
  border-bottom-left-radius: 4px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border: 1px solid #e0e0e0;
}

.tool-message {
  background-color: #fff3e0;
  border-left: 4px solid #ff9800;
  margin-right: 20%;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(255, 152, 0, 0.15);
}

.tool-response-message {
  background-color: #e8f5e9;
  border-left: 4px solid #4caf50;
  margin-right: 20%;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(76, 175, 80, 0.15);
}

.chat-input {
  display: flex;
  padding: 20px;
  border-top: 1px solid #eee;
  background-color: white;
  gap: 10px;
  
  input {
    flex: 1;
    padding: 14px 16px;
    border: 2px solid #e0e0e0;
    border-radius: 25px;
    font-size: 16px;
    transition: border-color 0.3s ease, box-shadow 0.3s ease;
    
    &:focus {
      outline: none;
      border-color: #667eea;
      box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
  }
  
  button {
    padding: 14px 24px;
    border: none;
    border-radius: 25px;
    cursor: pointer;
    font-size: 16px;
    font-weight: 500;
    transition: all 0.3s ease;
    min-width: 80px;
    
    &:not(:disabled) {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
      
      &:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
      }
      
      &:active {
        transform: translateY(0);
      }
    }
    
    &:disabled {
      background-color: #f0f0f0;
      color: #999;
      cursor: not-allowed;
    }
  }
  
  .reset-btn {
    margin-left: 10px;
    background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
    box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3);
    
    &:hover {
      box-shadow: 0 6px 20px rgba(255, 107, 107, 0.4);
    }
  }
}

.model-selector {
  padding: 20px;
  border-bottom: 1px solid #eee;
  background-color: white;
  text-align: center;
  
  label {
    font-weight: 500;
    color: #555;
    margin-right: 10px;
    font-size: 14px;
  }
  
  select {
    padding: 10px 14px;
    border-radius: 8px;
    border: 2px solid #e0e0e0;
    font-size: 14px;
    background-color: white;
    cursor: pointer;
    transition: border-color 0.3s ease;
    min-width: 200px;
    
    &:focus {
      outline: none;
      border-color: #667eea;
    }
  }
  
  button {
    padding: 10px 20px;
    margin-left: 10px;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    font-size: 14px;
    font-weight: 500;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    transition: all 0.3s ease;
    
    &:hover:not(:disabled) {
      transform: translateY(-2px);
      box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    &:disabled {
      opacity: 0.7;
      cursor: not-allowed;
    }
  }
}

.status {
  text-align: center;
  padding: 15px;
  color: #666;
  font-style: italic;
  background-color: white;
  font-size: 14px;
}

.tool-call-content {
  font-family: 'Consolas', 'Monaco', monospace;
  white-space: pre-wrap;
  font-size: 0.95em;
  background-color: rgba(0, 0, 0, 0.03);
  padding: 10px;
  border-radius: 6px;
  margin-top: 8px;
}

.message strong {
  display: block;
  margin-bottom: 4px;
  font-weight: 600;
  font-size: 0.9em;
  opacity: 0.8;
  
  &::after {
    content: '';
    display: block;
    width: 100%;
    height: 1px;
    background-color: rgba(0, 0, 0, 0.1);
    margin-top: 4px;
  }
}

.user-message strong {
  color: rgba(255, 255, 255, 0.9);
  
  &::after {
    background-color: rgba(255, 255, 255, 0.2);
  }
}

.loading {
  display: inline-block;
  width: 20px;
  height: 20px;
  border: 3px solid rgba(255,255,255,.3);
  border-radius: 50%;
  border-top-color: #fff;
  animation: spin 1s ease-in-out infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.audio-visualizer {
  width: 100%;
  height: 80px;
  background-color: #f0f0f0;
  border-radius: 8px;
  margin: 10px 0;
  display: none;
  
  &.active {
    display: block;
  }
}

.transcript {
  background-color: #e3f2fd;
  border: 1px solid #bbdefb;
  border-radius: 8px;
  padding: 15px;
  margin: 10px 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}
</style>
