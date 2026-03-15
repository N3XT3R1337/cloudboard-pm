import dayjs from 'dayjs'
import relativeTime from 'dayjs/plugin/relativeTime'

dayjs.extend(relativeTime)

export function formatDate(date: string | null): string {
  if (!date) return ''
  return dayjs(date).format('MMM D, YYYY')
}

export function formatDateTime(date: string | null): string {
  if (!date) return ''
  return dayjs(date).format('MMM D, YYYY h:mm A')
}

export function formatRelative(date: string | null): string {
  if (!date) return ''
  return dayjs(date).fromNow()
}

export function formatHours(hours: number): string {
  if (hours < 1) return `${Math.round(hours * 60)}m`
  const h = Math.floor(hours)
  const m = Math.round((hours - h) * 60)
  return m > 0 ? `${h}h ${m}m` : `${h}h`
}

export function formatStoryPoints(points: number | null): string {
  if (points === null || points === undefined) return '-'
  return String(points)
}

export function truncate(str: string, length: number): string {
  if (str.length <= length) return str
  return str.slice(0, length) + '...'
}

export function formatFileSize(bytes: number): string {
  if (bytes === 0) return '0 B'
  const k = 1024
  const sizes = ['B', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i]
}

export function getInitials(name: string): string {
  return name
    .split(' ')
    .map((n) => n[0])
    .join('')
    .toUpperCase()
    .slice(0, 2)
}

export function priorityColor(priority: string): string {
  const colors: Record<string, string> = {
    critical: '#ef4444',
    high: '#f97316',
    medium: '#eab308',
    low: '#22c55e',
    none: '#64748b'
  }
  return colors[priority] || colors.none
}

export function statusColor(status: string): string {
  const colors: Record<string, string> = {
    backlog: '#64748b',
    todo: '#94a3b8',
    in_progress: '#3b82f6',
    in_review: '#a855f7',
    done: '#22c55e',
    cancelled: '#ef4444'
  }
  return colors[status] || '#64748b'
}
