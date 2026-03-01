import request from './index'

export function getProductList(params) {
  return request.get('/system/product/list', { params })
}

export function getProductById(productId) {
  return request.get(`/system/product/${productId}`)
}

export function createProduct(data) {
  return request.post('/system/product', data)
}

export function updateProduct(data) {
  return request.put('/system/product', data)
}

export function deleteProducts(productIds) {
  return request.delete(`/system/product/${productIds}`)
}

export function changeProductStatus(data) {
  return request.put('/system/product/changeStatus', data)
}

export function getCategories() {
  return request.get('/system/product/categories')
}
