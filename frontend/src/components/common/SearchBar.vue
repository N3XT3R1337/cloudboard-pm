<template>
  <div class="search-bar" :class="{ focused }">
    <span class="search-icon">&#128269;</span>
    <input
      ref="inputRef"
      v-model="query"
      type="text"
      placeholder="Search issues... ( / )"
      @focus="focused = true"
      @blur="handleBlur"
      @input="handleSearch"
      @keydown.escape="clear"
    />
    <div v-if="focused && results.length > 0" class="search-results">
      <div
        v-for="issue in results"
        :key="issue.id"
        class="result-item"
        @mousedown="goToIssue(issue)"
      >
        <span class="result-key">{{ issue.key }}</span>
        <span class="result-title">{{ issue.title }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import type { Issue } from '@/types'
import { globalSearch } from '@/api/search'
import { useDebounceFn } from '@/composables/useDebounce'

const router = useRouter()
const route = useRoute()
const inputRef = ref<HTMLInputElement | null>(null)
const query = ref('')
const focused = ref(false)
const results = ref<Issue[]>([])

const { debounced: debouncedSearch } = useDebounceFn(async () => {
  if (!query.value.trim()) {
    results.value = []
    return
  }
  try {
    const res = await globalSearch(query.value)
    results.value = res.issues.slice(0, 10)
  } catch {
    results.value = []
  }
}, 300)

function handleSearch() {
  debouncedSearch()
}

function handleBlur() {
  setTimeout(() => {
    focused.value = false
  }, 200)
}

function goToIssue(issue: Issue) {
  router.push(`/projects/${issue.projectId}/issues/${issue.id}`)
  clear()
}

function clear() {
  query.value = ''
  results.value = []
  inputRef.value?.blur()
}

function handleGlobalKey(e: KeyboardEvent) {
  if (e.key === '/' && !focused.value) {
    const tag = (e.target as HTMLElement)?.tagName?.toLowerCase()
    if (tag !== 'input' && tag !== 'textarea') {
      e.preventDefault()
      inputRef.value?.focus()
    }
  }
}

onMounted(() => {
  document.addEventListener('keydown', handleGlobalKey)
})

onUnmounted(() => {
  document.removeEventListener('keydown', handleGlobalKey)
})
</script>

<style scoped>
.search-bar {
  position: relative;
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  transition: border-color var(--transition);
}

.search-bar.focused {
  border-color: var(--color-primary);
}

.search-icon {
  font-size: 14px;
  opacity: 0.5;
}

.search-bar input {
  flex: 1;
  border: none;
  background: transparent;
  color: var(--color-text);
  font-size: 13px;
  outline: none;
}

.search-bar input::placeholder {
  color: var(--color-text-muted);
}

.search-results {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  margin-top: 4px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  z-index: 100;
  max-height: 300px;
  overflow-y: auto;
}

.result-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  cursor: pointer;
  transition: background var(--transition);
}

.result-item:hover {
  background: var(--color-surface-hover);
}

.result-key {
  font-size: 12px;
  color: var(--color-text-muted);
  font-weight: 500;
}

.result-title {
  font-size: 13px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
</style>
