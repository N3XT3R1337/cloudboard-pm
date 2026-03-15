<template>
  <div v-if="links.length > 0" class="issue-links">
    <h4>Linked Issues</h4>
    <div class="links-list">
      <div v-for="link in links" :key="link.id" class="link-item">
        <span class="link-type">{{ link.linkType }}</span>
        <span class="link-key">{{ link.targetIssue?.key || link.sourceIssue?.key }}</span>
        <span class="link-title">{{ link.targetIssue?.title || link.sourceIssue?.title }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { IssueLink } from '@/types'

defineProps<{ links: IssueLink[] }>()
</script>

<style scoped>
.issue-links h4 {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text-secondary);
  margin-bottom: 8px;
}

.links-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.link-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 8px;
  background: var(--color-surface);
  border-radius: var(--radius-sm);
}

.link-type {
  font-size: 11px;
  color: var(--color-text-muted);
  text-transform: uppercase;
}

.link-key {
  font-size: 12px;
  color: var(--color-primary);
  font-weight: 500;
}

.link-title {
  flex: 1;
  font-size: 13px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
</style>
