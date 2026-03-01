import request from './index'

export function getModels() {
  return request.get('/ai/models')
}

export function initializeSession(data) {
  return request.post('/ai/initialize', data)
}

export function getSessionInfo(sessionId) {
  return request.get(`/ai/session/${sessionId}`)
}

export function getAIConfig() {
  return request.get('/ai/config')
}

export function resetConversation(conversationId) {
  const formData = new FormData()
  formData.append('conversation_id', conversationId)
  return request.post('/ai/reset_conversation', formData)
}

export function processAudio(formData) {
  return request.post('/ai/process_audio', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}
