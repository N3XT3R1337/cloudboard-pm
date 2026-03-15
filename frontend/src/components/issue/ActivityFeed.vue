<template>
  <div class="activity-feed">
    <h4>Activity</h4>
    <div v-if="activities.length === 0" class="empty">No activity yet</div>
    <div v-else class="activities">
      <div v-for="activity in activities" :key="activity.id" class="activity-item">
        <Avatar :user="activity.user" :size="24" />
        <div class="activity-content">
          <span class="activity-user">{{ activity.user.displayName }}</span>
          <span class="activity-action">{{ formatAction(activity) }}</span>
          <span class="activity-time">{{ formatRelative(activity.createdAt) }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import type { Activity } from '@/types'
import { formatRelative } from '@/utils/formatters'
import apiClient from '@/api/client'
import Avatar from '@/components/common/Avatar.vue'

const props = defineProps<{
  issueId: string
  projectId: string
}>()

const activities = ref<Activity[]>([])

onMounted(async () => {
  try {
    const res = await apiClient.get(`/projects/${props.projectId}/issues/${props.issueId}/activities`)
    activities.value = res.data
  } catch {
    activities.value = []
  }
})

function formatAction(activity: Activity): string {
  if (activity.field) {
    return `changed ${activity.field} from "${activity.oldValue || 'none'}" to "${activity.newValue || 'none'}"`
  }
  return activity.action
}
</script>

<style scoped>
.activity-feed h4 {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text-secondary);
  margin-bottom: 12px;
}

.empty {
  font-size: 13px;
  color: var(--color-text-muted);
}

.activities {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.activity-item {
  display: flex;
  align-items: flex-start;
  gap: 8px;
}

.activity-content {
  font-size: 13px;
  line-height: 1.5;
}

.activity-user {
  font-weight: 600;
}

.activity-action {
  color: var(--color-text-secondary);
}

.activity-time {
  display: block;
  font-size: 11px;
  color: var(--color-text-muted);
}
</style>
