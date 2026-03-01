import { ref, onMounted, onUnmounted } from 'vue'

export function useResponsive() {
  const deviceType = ref('desktop')
  const isMobile = ref(false)
  const isTablet = ref(false)
  const isDesktop = ref(true)
  const screenWidth = ref(window.innerWidth)

  function checkDevice() {
    screenWidth.value = window.innerWidth
    
    if (window.innerWidth < 768) {
      deviceType.value = 'mobile'
      isMobile.value = true
      isTablet.value = false
      isDesktop.value = false
    } else if (window.innerWidth < 992) {
      deviceType.value = 'tablet'
      isMobile.value = false
      isTablet.value = true
      isDesktop.value = false
    } else {
      deviceType.value = 'desktop'
      isMobile.value = false
      isTablet.value = false
      isDesktop.value = true
    }
  }

  onMounted(() => {
    checkDevice()
    window.addEventListener('resize', checkDevice)
  })

  onUnmounted(() => {
    window.removeEventListener('resize', checkDevice)
  })

  return { deviceType, isMobile, isTablet, isDesktop, screenWidth }
}
