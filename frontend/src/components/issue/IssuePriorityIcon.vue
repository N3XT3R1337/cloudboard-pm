<template>
  <span class="priority-icon" :style="{ color: iconColor }" :title="priority">
    {{ icon }}
  </span>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { IssuePriority } from '@/types'
import { priorityColor } from '@/utils/formatters'

const props = defineProps<{ priority: IssuePriority }>()

const iconColor = computed(() => priorityColor(props.priority))

const icon = computed(() => {
  const icons: Record<string, string> = {
    critical: '&#9650;',
    high: '&#9650;',
    medium: '&#9644;',
    low: '&#9660;',
    none: '&#9644;'
  }
  return icons[props.priority] || icons.none
})
</script>

<style scoped>
.priority-icon {
  font-size: 12px;
  line-height: 1;
  flex-shrink: 0;
}
</style>
