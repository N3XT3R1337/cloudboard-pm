<template>
  <span class="wip-limit" :class="{ exceeded: current > limit, warning: current === limit }">
    {{ current }}/{{ limit }}
  </span>
</template>

<script setup lang="ts">
defineProps<{
  current: number
  limit: number
}>()
</script>

<style scoped>
.wip-limit {
  font-size: 11px;
  font-weight: 600;
  padding: 2px 6px;
  border-radius: var(--radius-sm);
  background: var(--color-bg);
  color: var(--color-text-muted);
}

.wip-limit.warning {
  color: var(--color-warning);
  background: rgba(234, 179, 8, 0.15);
}

.wip-limit.exceeded {
  color: var(--color-danger);
  background: rgba(239, 68, 68, 0.15);
}
</style>
