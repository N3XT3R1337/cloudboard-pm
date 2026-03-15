<template>
  <div class="mention-input-wrapper">
    <textarea
      ref="textareaRef"
      :value="modelValue"
      class="mention-textarea"
      :placeholder="placeholder"
      @input="handleInput"
      @keydown="handleKeydown"
    ></textarea>
    <div v-if="showSuggestions" class="suggestions-dropdown">
      <div
        v-for="(user, index) in filteredUsers"
        :key="user.id"
        class="suggestion-item"
        :class="{ active: index === activeIndex }"
        @mousedown="selectUser(user)"
      >
        <Avatar :user="user" :size="22" />
        <span>{{ user.displayName }}</span>
      </div>
      <div v-if="filteredUsers.length === 0" class="no-results">No users found</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import type { User } from '@/types'
import { getUsers } from '@/api/teams'
import Avatar from './Avatar.vue'

withDefaults(defineProps<{
  modelValue: string
  placeholder?: string
}>(), {
  placeholder: 'Type @ to mention someone...'
})

const emit = defineEmits<{
  'update:modelValue': [value: string]
}>()

const textareaRef = ref<HTMLTextAreaElement | null>(null)
const users = ref<User[]>([])
const showSuggestions = ref(false)
const mentionQuery = ref('')
const activeIndex = ref(0)
const mentionStart = ref(-1)

onMounted(async () => {
  try {
    users.value = await getUsers()
  } catch {
    users.value = []
  }
})

const filteredUsers = computed(() => {
  if (!mentionQuery.value) return users.value.slice(0, 5)
  const q = mentionQuery.value.toLowerCase()
  return users.value.filter((u) =>
    u.displayName.toLowerCase().includes(q) || u.username.toLowerCase().includes(q)
  ).slice(0, 5)
})

function handleInput(e: Event) {
  const target = e.target as HTMLTextAreaElement
  const value = target.value
  emit('update:modelValue', value)

  const cursorPos = target.selectionStart || 0
  const textBefore = value.slice(0, cursorPos)
  const atIndex = textBefore.lastIndexOf('@')

  if (atIndex >= 0 && (atIndex === 0 || textBefore[atIndex - 1] === ' ' || textBefore[atIndex - 1] === '\n')) {
    const query = textBefore.slice(atIndex + 1)
    if (!query.includes(' ')) {
      mentionQuery.value = query
      mentionStart.value = atIndex
      showSuggestions.value = true
      activeIndex.value = 0
      return
    }
  }
  showSuggestions.value = false
}

function handleKeydown(e: KeyboardEvent) {
  if (!showSuggestions.value) return

  if (e.key === 'ArrowDown') {
    e.preventDefault()
    activeIndex.value = Math.min(activeIndex.value + 1, filteredUsers.value.length - 1)
  } else if (e.key === 'ArrowUp') {
    e.preventDefault()
    activeIndex.value = Math.max(activeIndex.value - 1, 0)
  } else if (e.key === 'Enter' && filteredUsers.value.length > 0) {
    e.preventDefault()
    selectUser(filteredUsers.value[activeIndex.value])
  } else if (e.key === 'Escape') {
    showSuggestions.value = false
  }
}

function selectUser(user: User) {
  const textarea = textareaRef.value
  if (!textarea) return

  const value = textarea.value
  const before = value.slice(0, mentionStart.value)
  const after = value.slice(textarea.selectionStart || 0)
  const newValue = `${before}@${user.username} ${after}`

  emit('update:modelValue', newValue)
  showSuggestions.value = false

  requestAnimationFrame(() => {
    const pos = mentionStart.value + user.username.length + 2
    textarea.setSelectionRange(pos, pos)
    textarea.focus()
  })
}
</script>

<style scoped>
.mention-input-wrapper {
  position: relative;
  flex: 1;
}

.mention-textarea {
  width: 100%;
  min-height: 60px;
  padding: 8px 10px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  resize: vertical;
  outline: none;
  font-family: inherit;
}

.mention-textarea:focus {
  border-color: var(--color-primary);
}

.suggestions-dropdown {
  position: absolute;
  bottom: 100%;
  left: 0;
  width: 240px;
  margin-bottom: 4px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  z-index: 50;
  overflow: hidden;
}

.suggestion-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  cursor: pointer;
  font-size: 13px;
}

.suggestion-item:hover,
.suggestion-item.active {
  background: var(--color-surface-hover);
}

.no-results {
  padding: 8px 12px;
  font-size: 12px;
  color: var(--color-text-muted);
}
</style>
