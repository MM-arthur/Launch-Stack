import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { login, logout, getCaptcha } from '@/api/auth'
import { getUserInfo } from '@/api/user'
import { getRouters } from '@/api/menu'
import { getToken, setToken, removeToken } from '@/utils/auth'
import router from '@/router'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(getToken() || '')
  const userInfo = ref(null)
  const routers = ref([])
  const captcha = ref({ img: '', uuid: '' })

  const isLoggedIn = computed(() => !!token.value)
  const permissions = computed(() => userInfo.value?.permissions || [])
  const roles = computed(() => userInfo.value?.roles || [])
  const roleIds = computed(() => userInfo.value?.roleIds || [])

  async function loginAction(params) {
    const res = await login(params)
    token.value = res.token
    setToken(res.token)
    await getUserInfoAction()
    await getRoutersAction()
    return res
  }

  async function getUserInfoAction() {
    const res = await getUserInfo()
    userInfo.value = res.user || res
    return res
  }

  async function getRoutersAction() {
    const res = await getRouters()
    routers.value = res.data || res
    return res
  }

  async function logoutAction() {
    try {
      await logout()
    } catch (e) {
      console.error('Logout error:', e)
    }
    token.value = ''
    userInfo.value = null
    routers.value = []
    removeToken()
    router.push('/login')
  }

  async function getCaptchaAction() {
    const res = await getCaptcha()
    captcha.value = {
      img: res.img,
      uuid: res.uuid
    }
    return res
  }

  function hasPermission(permission) {
    return permissions.value.includes(permission)
  }

  function hasRole(role) {
    return roles.value.includes(role)
  }

  return {
    token,
    userInfo,
    routers,
    captcha,
    isLoggedIn,
    permissions,
    roles,
    roleIds,
    loginAction,
    logoutAction,
    getUserInfoAction,
    getRoutersAction,
    getCaptchaAction,
    hasPermission,
    hasRole
  }
})
