import { onMounted, onUnmounted, ref, type Ref } from 'vue'
import Sortable from 'sortablejs'

export interface DragDropOptions {
  group?: string | { name: string; pull?: boolean | string; put?: boolean | string[] }
  handle?: string
  animation?: number
  onSort?: (oldIndex: number, newIndex: number, fromId: string, toId: string) => void
}

export function useDragDrop(containerRef: Ref<HTMLElement | null>, options: DragDropOptions = {}) {
  const isDragging = ref(false)
  let sortable: Sortable | null = null

  onMounted(() => {
    if (!containerRef.value) return

    sortable = new Sortable(containerRef.value, {
      group: options.group || 'default',
      handle: options.handle,
      animation: options.animation ?? 150,
      ghostClass: 'sortable-ghost',
      chosenClass: 'sortable-chosen',
      dragClass: 'sortable-drag',
      onStart: () => {
        isDragging.value = true
      },
      onEnd: (evt: { oldIndex?: number; newIndex?: number; from: HTMLElement; to: HTMLElement }) => {
        isDragging.value = false
        if (options.onSort) {
          options.onSort(
            evt.oldIndex ?? 0,
            evt.newIndex ?? 0,
            evt.from.dataset.columnId || evt.from.dataset.id || '',
            evt.to.dataset.columnId || evt.to.dataset.id || ''
          )
        }
      }
    })
  })

  onUnmounted(() => {
    sortable?.destroy()
  })

  return { isDragging }
}
