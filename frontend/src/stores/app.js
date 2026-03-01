import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore('app', () => {
  const sidebar = ref(true)
  const device = ref('desktop')
  const loading = ref(false)

  function toggleSidebar() {
    sidebar.value = !sidebar.value
  }

  function closeSidebar() {
    sidebar.value = false
  }

  function setDevice(val) {
    device.value = val
  }

  function setLoading(val) {
    loading.value = val
  }

  return {
    sidebar,
    device,
    loading,
    toggleSidebar,
    closeSidebar,
    setDevice,
    setLoading
  }
})
