export interface DragItem {
  id: string
  type: string
  data: Record<string, unknown>
}

export interface DropZone {
  id: string
  accepts: string[]
}

export function canDrop(item: DragItem, zone: DropZone): boolean {
  return zone.accepts.includes(item.type)
}

export function getInsertIndex(container: HTMLElement, y: number): number {
  const children = Array.from(container.children) as HTMLElement[]
  for (let i = 0; i < children.length; i++) {
    const rect = children[i].getBoundingClientRect()
    const midY = rect.top + rect.height / 2
    if (y < midY) return i
  }
  return children.length
}

export function createSortableOptions(onEnd: (oldIndex: number, newIndex: number, fromId: string, toId: string) => void) {
  return {
    animation: 150,
    ghostClass: 'sortable-ghost',
    chosenClass: 'sortable-chosen',
    dragClass: 'sortable-drag',
    onEnd: (evt: { oldIndex?: number; newIndex?: number; from: HTMLElement; to: HTMLElement }) => {
      const oldIndex = evt.oldIndex ?? 0
      const newIndex = evt.newIndex ?? 0
      const fromId = evt.from.dataset.id || ''
      const toId = evt.to.dataset.id || ''
      onEnd(oldIndex, newIndex, fromId, toId)
    }
  }
}
