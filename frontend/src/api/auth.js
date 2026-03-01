import request from './index'

export function login(data) {
  return request.post('/auth/login', data)
}

export function logout() {
  return request.delete('/auth/logout')
}

export function getCaptcha() {
  return request.get('/code')
}

export function register(data) {
  return request.post('/auth/register', data)
}
