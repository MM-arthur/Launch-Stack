import request from './index'

export function getRouters() {
  return request.get('/system/menu/getRouters')
}

export function getMenuList(params) {
  return request.get('/system/menu/list', { params })
}

export function getMenuById(menuId) {
  return request.get(`/system/menu/${menuId}`)
}
