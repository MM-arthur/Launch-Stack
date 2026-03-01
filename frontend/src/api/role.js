import request from './index'

export function getRoleList(params) {
  return request.get('/system/role/list', { params })
}

export function getRoleById(roleId) {
  return request.get(`/system/role/${roleId}`)
}

export function createRole(data) {
  return request.post('/system/role', data)
}

export function updateRole(data) {
  return request.put('/system/role', data)
}

export function deleteRole(roleId) {
  return request.delete(`/system/role/${roleId}`)
}

export function changeRoleStatus(data) {
  return request.put('/system/role/changeStatus', data)
}

export function getRoleOptions() {
  return request.get('/system/role/optionselect')
}

export function assignMenus(data) {
  return request.put('/system/role/assignMenus', data)
}
