import request from './index'

export function getUserList(params) {
  return request.get('/system/user/list', { params })
}

export function getUserById(userId) {
  return request.get(`/system/user/${userId}`)
}

export function createUser(data) {
  return request.post('/system/user', data)
}

export function updateUser(data) {
  return request.put('/system/user', data)
}

export function deleteUsers(userIds) {
  return request.delete(`/system/user/${userIds}`)
}

export function resetPassword(data) {
  return request.put('/system/user/resetPwd', data)
}

export function changeUserStatus(data) {
  return request.put('/system/user/changeStatus', data)
}

export function getProfile() {
  return request.get('/system/user/profile')
}

export function updateProfile(data) {
  return request.put('/system/user/profile', data)
}

export function updatePassword(data) {
  return request.put('/system/user/profile/updatePwd', data)
}

export function getUserInfo() {
  return request.get('/system/user/getInfo')
}
