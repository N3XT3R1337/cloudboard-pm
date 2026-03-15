import { onMounted, onUnmounted, ref } from 'vue'
import type { KeyBinding } from '@/utils/keyboard'
import { createKeyHandler } from '@/utils/keyboard'

export function useKeyboardNav(bindings: KeyBinding[]) {
  const activeIndex = ref(-1)

  const handler = createKeyHandler(bindings)

  onMounted(() => {
    document.addEventListener('keydown', handler)
  })

  onUnmounted(() => {
    document.removeEventListener('keydown', handler)
  })

  function moveUp(total: number) {
    activeIndex.value = activeIndex.value <= 0 ? total - 1 : activeIndex.value - 1
  }

  function moveDown(total: number) {
    activeIndex.value = activeIndex.value >= total - 1 ? 0 : activeIndex.value + 1
  }

  function reset() {
    activeIndex.value = -1
  }

  return { activeIndex, moveUp, moveDown, reset }
}
