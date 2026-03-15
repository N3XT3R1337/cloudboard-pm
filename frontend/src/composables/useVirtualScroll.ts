import { ref, computed, onMounted, onUnmounted, type Ref, type CSSProperties } from 'vue'
import { calculateVisibleRange } from '@/utils/virtual-scroll'

export function useVirtualScroll(
  containerRef: Ref<HTMLElement | null>,
  totalItems: Ref<number>,
  itemHeight: number,
  overscan = 5
) {
  const scrollTop = ref(0)
  const containerHeight = ref(0)

  const visibleRange = computed(() =>
    calculateVisibleRange(scrollTop.value, {
      itemHeight,
      containerHeight: containerHeight.value,
      overscan,
      totalItems: totalItems.value
    })
  )

  const visibleItems = computed(() => {
    const { startIndex, endIndex } = visibleRange.value
    const items: { index: number; style: CSSProperties }[] = []
    for (let i = startIndex; i <= endIndex; i++) {
      items.push({
        index: i,
        style: {
          position: 'absolute' as const,
          top: `${i * itemHeight}px`,
          height: `${itemHeight}px`,
          width: '100%'
        }
      })
    }
    return items
  })

  const totalHeight = computed(() => totalItems.value * itemHeight)

  function onScroll() {
    if (containerRef.value) {
      scrollTop.value = containerRef.value.scrollTop
    }
  }

  function updateContainerHeight() {
    if (containerRef.value) {
      containerHeight.value = containerRef.value.clientHeight
    }
  }

  let resizeObserver: ResizeObserver | null = null

  onMounted(() => {
    if (containerRef.value) {
      containerRef.value.addEventListener('scroll', onScroll, { passive: true })
      updateContainerHeight()
      resizeObserver = new ResizeObserver(updateContainerHeight)
      resizeObserver.observe(containerRef.value)
    }
  })

  onUnmounted(() => {
    if (containerRef.value) {
      containerRef.value.removeEventListener('scroll', onScroll)
    }
    resizeObserver?.disconnect()
  })

  function scrollToIndex(index: number) {
    if (containerRef.value) {
      containerRef.value.scrollTop = index * itemHeight
    }
  }

  return { visibleItems, totalHeight, scrollToIndex, visibleRange }
}
