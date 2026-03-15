import { ref, nextTick } from 'vue'

export function useInlineEdit<T = string>(
  initialValue: T,
  onSave: (value: T) => Promise<void> | void
) {
  const editing = ref(false)
  const editValue = ref<T>(initialValue)
  const saving = ref(false)
  const inputRef = ref<HTMLElement | null>(null)

  function startEdit() {
    editing.value = true
    nextTick(() => {
      if (inputRef.value) {
        inputRef.value.focus()
        if (inputRef.value instanceof HTMLInputElement || inputRef.value instanceof HTMLTextAreaElement) {
          inputRef.value.select()
        }
      }
    })
  }

  async function save() {
    if (saving.value) return
    saving.value = true
    try {
      await onSave(editValue.value as T)
      editing.value = false
    } finally {
      saving.value = false
    }
  }

  function cancel() {
    editing.value = false
    editValue.value = initialValue
  }

  function handleKeydown(e: KeyboardEvent) {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      save()
    } else if (e.key === 'Escape') {
      cancel()
    }
  }

  function setValue(val: T) {
    editValue.value = val
    initialValue = val
  }

  return { editing, editValue, saving, inputRef, startEdit, save, cancel, handleKeydown, setValue }
}
