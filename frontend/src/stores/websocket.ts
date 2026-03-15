import { defineStore } from 'pinia'
import { ref } from 'vue'
import mitt from 'mitt'
import type { WebSocketMessage } from '@/types'

type Events = {
  [key: string]: Record<string, unknown>
}

const emitter = mitt<Events>()

export const useWebSocketStore = defineStore('websocket', () => {
  const connected = ref(false)
  const socket = ref<WebSocket | null>(null)
  const reconnectAttempts = ref(0)
  const maxReconnectAttempts = 10
  let reconnectTimer: ReturnType<typeof setTimeout> | null = null

  function connect(projectId: string) {
    const token = localStorage.getItem('token')
    if (!token) return

    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
    const wsUrl = `${protocol}//${window.location.host}/ws/projects/${projectId}?token=${token}`

    if (socket.value) {
      socket.value.close()
    }

    const ws = new WebSocket(wsUrl)
    socket.value = ws

    ws.onopen = () => {
      connected.value = true
      reconnectAttempts.value = 0
    }

    ws.onmessage = (event) => {
      try {
        const message: WebSocketMessage = JSON.parse(event.data)
        emitter.emit(message.type, message.payload)
      } catch {
      }
    }

    ws.onclose = () => {
      connected.value = false
      socket.value = null
      attemptReconnect(projectId)
    }

    ws.onerror = () => {
      ws.close()
    }
  }

  function attemptReconnect(projectId: string) {
    if (reconnectAttempts.value >= maxReconnectAttempts) return
    if (reconnectTimer) clearTimeout(reconnectTimer)

    const delay = Math.min(1000 * Math.pow(2, reconnectAttempts.value), 30000)
    reconnectTimer = setTimeout(() => {
      reconnectAttempts.value++
      connect(projectId)
    }, delay)
  }

  function disconnect() {
    if (reconnectTimer) {
      clearTimeout(reconnectTimer)
      reconnectTimer = null
    }
    reconnectAttempts.value = maxReconnectAttempts
    if (socket.value) {
      socket.value.close()
      socket.value = null
    }
    connected.value = false
  }

  function send(message: WebSocketMessage) {
    if (socket.value?.readyState === WebSocket.OPEN) {
      socket.value.send(JSON.stringify(message))
    }
  }

  function on(event: string, handler: (payload: Record<string, unknown>) => void) {
    emitter.on(event, handler)
  }

  function off(event: string, handler: (payload: Record<string, unknown>) => void) {
    emitter.off(event, handler)
  }

  return { connected, connect, disconnect, send, on, off }
})
