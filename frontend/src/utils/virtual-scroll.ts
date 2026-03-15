export interface VirtualScrollOptions {
  itemHeight: number
  containerHeight: number
  overscan: number
  totalItems: number
}

export interface VirtualScrollResult {
  startIndex: number
  endIndex: number
  offsetTop: number
  totalHeight: number
  visibleCount: number
}

export function calculateVisibleRange(scrollTop: number, options: VirtualScrollOptions): VirtualScrollResult {
  const { itemHeight, containerHeight, overscan, totalItems } = options
  const visibleCount = Math.ceil(containerHeight / itemHeight)
  const startIndex = Math.max(0, Math.floor(scrollTop / itemHeight) - overscan)
  const endIndex = Math.min(totalItems - 1, startIndex + visibleCount + overscan * 2)
  const offsetTop = startIndex * itemHeight
  const totalHeight = totalItems * itemHeight

  return { startIndex, endIndex, offsetTop, totalHeight, visibleCount }
}

export function getScrollProgress(scrollTop: number, containerHeight: number, totalHeight: number): number {
  if (totalHeight <= containerHeight) return 1
  return scrollTop / (totalHeight - containerHeight)
}
