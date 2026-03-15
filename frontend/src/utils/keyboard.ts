export interface KeyBinding {
  key: string
  ctrl?: boolean
  shift?: boolean
  alt?: boolean
  handler: (e: KeyboardEvent) => void
  description?: string
}

export function matchesBinding(e: KeyboardEvent, binding: KeyBinding): boolean {
  if (e.key.toLowerCase() !== binding.key.toLowerCase()) return false
  if (binding.ctrl && !e.ctrlKey && !e.metaKey) return false
  if (binding.shift && !e.shiftKey) return false
  if (binding.alt && !e.altKey) return false
  return true
}

export function isInputElement(target: EventTarget | null): boolean {
  if (!target) return false
  const el = target as HTMLElement
  const tag = el.tagName?.toLowerCase()
  return tag === 'input' || tag === 'textarea' || tag === 'select' || el.isContentEditable
}

export function createKeyHandler(bindings: KeyBinding[]) {
  return (e: KeyboardEvent) => {
    if (isInputElement(e.target)) return
    for (const binding of bindings) {
      if (matchesBinding(e, binding)) {
        e.preventDefault()
        binding.handler(e)
        break
      }
    }
  }
}
