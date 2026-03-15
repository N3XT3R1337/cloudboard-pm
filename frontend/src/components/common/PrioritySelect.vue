<template>
  <div class="priority-select" ref="wrapperRef">
    <button class="select-trigger" @click="open = !open">
      <span class="priority-dot" :style="{ background: priorityColor(value) }"></span>
      <span>{{ priorityLabel }}</span>
    </button>
    <div v-if="open" class="select-dropdown">
      <div
        v-for="option in options"
        :key="option.value"
        class="select-option"
        @click="select(option.value)"
      >
        <span class="priority-dot" :style="{ background: priorityColor(option.value) }"></span>
        <span>{{ option.label }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import type { IssuePriority } from '@/types'
import { priorityColor } from '@/utils/formatters'

const props = defineProps<{ value: IssuePriority }>()
const emit = defineEmits<{ update: [value: IssuePriority] }>()

const open = ref(false)
const wrapperRef = ref<HTMLElement | null>(null)

const options = [
  { value: 'critical', label: 'Critical' },
  { value: 'high', label: 'High' },
  { value: 'medium', label: 'Medium' },
  { value: 'low', label: 'Low' },
  { value: 'none', label: 'None' }
]

const priorityLabel = computed(() =>
  options.find((o) => o.value === props.value)?.label || props.value
)

function select(value: string) {
  emit('update', value as IssuePriority)
  open.value = false
}

function handleClickOutside(e: MouseEvent) {
  if (wrapperRef.value && !wrapperRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

onMounted(() => document.addEventListener('click', handleClickOutside))
onUnmounted(() => document.removeEventListener('click', handleClickOutside))
</script>

<style scoped>
.priority-select {
  position: relative;
}

.select-trigger {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 4px 8px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  cursor: pointer;
  width: 100%;
}

.select-trigger:hover {
  border-color: var(--color-text-muted);
}

.priority-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  flex-shrink: 0;
}

.select-dropdown {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  margin-top: 4px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  z-index: 50;
}

.select-option {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 10px;
  cursor: pointer;
  font-size: 13px;
}

.select-option:hover {
  background: var(--color-surface-hover);
}
</style>
