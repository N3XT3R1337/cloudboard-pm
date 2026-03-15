<template>
  <div class="epic-list">
    <EpicCard
      v-for="epic in epics"
      :key="epic.id"
      :epic="epic"
      @edit="$emit('edit', epic)"
      @delete="$emit('delete', epic.id)"
    />
    <div v-if="epics.length === 0" class="empty">No epics yet</div>
  </div>
</template>

<script setup lang="ts">
import type { Epic } from '@/types'
import EpicCard from './EpicCard.vue'

defineProps<{ epics: Epic[] }>()
defineEmits<{
  edit: [epic: Epic]
  delete: [epicId: string]
}>()
</script>

<style scoped>
.epic-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.empty {
  text-align: center;
  padding: 40px;
  color: var(--color-text-muted);
}
</style>
