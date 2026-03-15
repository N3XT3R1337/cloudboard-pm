<template>
  <div class="sp-select" ref="wrapperRef">
    <button class="select-trigger" @click="open = !open">
      {{ value !== null ? value : 'None' }}
    </button>
    <div v-if="open" class="select-dropdown">
      <div class="select-option" @click="select(null)">None</div>
      <div
        v-for="point in points"
        :key="point"
        class="select-option"
        :class="{ selected: value === point }"
        @click="select(point)"
      >
        {{ point }}
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

defineProps<{ value: number | null }>()
const emit = defineEmits<{ update: [value: number | null] }>()

const open = ref(false)
const wrapperRef = ref<HTMLElement | null>(null)
const points = [1, 2, 3, 5, 8, 13, 21]

function select(value: number | null) {
  emit('update', value)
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
.sp-select {
  position: relative;
}

.select-trigger {
  padding: 4px 8px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  cursor: pointer;
  width: 100%;
  text-align: left;
}

.select-trigger:hover {
  border-color: var(--color-text-muted);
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
  padding: 6px 10px;
  cursor: pointer;
  font-size: 13px;
}

.select-option:hover {
  background: var(--color-surface-hover);
}

.select-option.selected {
  color: var(--color-primary);
  font-weight: 600;
}
</style>
