<template>
  <span class="badge" :style="badgeStyle">{{ text }}</span>
</template>

<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{
  text: string
  color: string
}>()

const badgeStyle = computed(() => ({
  background: props.color + '22',
  color: props.color,
  borderColor: props.color + '44'
}))
</script>

<style scoped>
.badge {
  display: inline-block;
  font-size: 10px;
  font-weight: 600;
  padding: 1px 6px;
  border-radius: 10px;
  border: 1px solid;
  white-space: nowrap;
}
</style>
