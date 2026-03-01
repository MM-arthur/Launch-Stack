import dayjs from 'dayjs'

export function formatDate(date, format = 'YYYY-MM-DD HH:mm:ss') {
  if (!date) return ''
  return dayjs(date).format(format)
}

export function formatTime(date) {
  if (!date) return ''
  return dayjs(date).format('HH:mm:ss')
}

export function formatDateOnly(date) {
  if (!date) return ''
  return dayjs(date).format('YYYY-MM-DD')
}
