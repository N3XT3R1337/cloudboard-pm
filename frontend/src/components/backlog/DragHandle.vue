<template>
  <span class="drag-handle">
    <span class="dots">&#8942;&#8942;</span>
  </span>
</template>

<script setup lang="ts">
</script>

<style scoped>
.drag-handle {
  display: flex;
  align-items: center;
  cursor: grab;
  color: var(--color-text-muted);
  padding: 0 2px;
  flex-shrink: 0;
}

.drag-handle:active {
  cursor: grabbing;
}

.dots {
  font-size: 12px;
  letter-spacing: -3px;
  line-height: 1;
}
</style>
