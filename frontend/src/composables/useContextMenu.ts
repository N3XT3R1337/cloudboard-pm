import { ref, onMounted, onUnmounted } from 'vue'
import type { MenuItem } from '@/types'

export function useContextMenu() {
  const visible = ref(false)
  const x = ref(0)
  const y = ref(0)
  const items = ref<MenuItem[]>([])
  const activeIndex = ref(-1)

  function show(event: MouseEvent, menuItems: MenuItem[]) {
    event.preventDefault()
    event.stopPropagation()
    items.value = menuItems
    x.value = event.clientX
    y.value = event.clientY
    visible.value = true
    activeIndex.value = -1
  }

  function hide() {
    visible.value = false
    items.value = []
    activeIndex.value = -1
  }

  function handleKeydown(e: KeyboardEvent) {
    if (!visible.value) return

    if (e.key === 'Escape') {
      hide()
      return
    }

    const enabledItems = items.value.filter((i) => !i.disabled && !i.separator)

    if (e.key === 'ArrowDown') {
      e.preventDefault()
      activeIndex.value = (activeIndex.value + 1) % enabledItems.length
    } else if (e.key === 'ArrowUp') {
      e.preventDefault()
      activeIndex.value = activeIndex.value <= 0 ? enabledItems.length - 1 : activeIndex.value - 1
    } else if (e.key === 'Enter' && activeIndex.value >= 0) {
      e.preventDefault()
      enabledItems[activeIndex.value]?.action()
      hide()
    }
  }

  function handleClick() {
    if (visible.value) hide()
  }

  onMounted(() => {
    document.addEventListener('click', handleClick)
    document.addEventListener('keydown', handleKeydown)
  })

  onUnmounted(() => {
    document.removeEventListener('click', handleClick)
    document.removeEventListener('keydown', handleKeydown)
  })

  return { visible, x, y, items, activeIndex, show, hide }
}
