<template>
  <span class="type-badge" :style="{ color: typeColor }">
    {{ icon }}
  </span>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { IssueType } from '@/types'

const props = defineProps<{ type: IssueType }>()

const typeColor = computed(() => {
  const colors: Record<string, string> = {
    story: '#22c55e',
    bug: '#ef4444',
    task: '#3b82f6',
    epic: '#a855f7',
    subtask: '#64748b'
  }
  return colors[props.type] || '#64748b'
})

const icon = computed(() => {
  const icons: Record<string, string> = {
    story: '&#9632;',
    bug: '&#9679;',
    task: '&#9744;',
    epic: '&#9733;',
    subtask: '&#9642;'
  }
  return icons[props.type] || '&#9632;'
})
</script>

<style scoped>
.type-badge {
  font-size: 14px;
  line-height: 1;
  flex-shrink: 0;
}
</style>
