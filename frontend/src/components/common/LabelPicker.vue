<template>
  <div class="label-picker" ref="wrapperRef">
    <div class="labels-display" @click="open = !open">
      <Badge v-for="label in selected" :key="label.id" :color="label.color" :text="label.name" />
      <span v-if="selected.length === 0" class="no-labels">No labels</span>
    </div>
    <div v-if="open" class="picker-dropdown">
      <div
        v-for="label in allLabels"
        :key="label.id"
        class="label-option"
        @click="toggleLabel(label)"
      >
        <span class="label-dot" :style="{ background: label.color }"></span>
        <span>{{ label.name }}</span>
        <span v-if="isSelected(label)" class="check">&#10003;</span>
      </div>
      <div v-if="allLabels.length === 0" class="no-options">No labels available</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import type { Label } from '@/types'
import { useLabelsStore } from '@/stores/labels'
import Badge from './Badge.vue'

const props = defineProps<{
  selected: Label[]
  projectId: string
}>()

const labelsStore = useLabelsStore()
const open = ref(false)
const wrapperRef = ref<HTMLElement | null>(null)
const allLabels = ref<Label[]>([])

onMounted(async () => {
  await labelsStore.fetchLabels(props.projectId)
  allLabels.value = labelsStore.labels
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => document.removeEventListener('click', handleClickOutside))

function handleClickOutside(e: MouseEvent) {
  if (wrapperRef.value && !wrapperRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

function isSelected(label: Label): boolean {
  return props.selected.some((l) => l.id === label.id)
}

function toggleLabel(_label: Label) {
  open.value = false
}
</script>

<style scoped>
.label-picker {
  position: relative;
}

.labels-display {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  min-height: 28px;
  cursor: pointer;
  padding: 2px;
  border-radius: var(--radius-sm);
}

.labels-display:hover {
  background: var(--color-surface-hover);
}

.no-labels {
  font-size: 13px;
  color: var(--color-text-muted);
}

.picker-dropdown {
  position: absolute;
  top: 100%;
  left: 0;
  width: 220px;
  margin-top: 4px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  z-index: 50;
  max-height: 200px;
  overflow-y: auto;
}

.label-option {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 10px;
  cursor: pointer;
  font-size: 13px;
}

.label-option:hover {
  background: var(--color-surface-hover);
}

.label-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  flex-shrink: 0;
}

.check {
  margin-left: auto;
  color: var(--color-primary);
  font-size: 14px;
}

.no-options {
  padding: 8px 10px;
  font-size: 12px;
  color: var(--color-text-muted);
}
</style>
