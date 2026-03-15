<template>
  <div class="issue-detail-view">
    <div v-if="issuesStore.loading && !issuesStore.currentIssue" class="loading-state">
      <LoadingSpinner />
    </div>
    <IssueDetail
      v-else-if="issuesStore.currentIssue"
      :issue="issuesStore.currentIssue"
      :project-id="projectId"
      @update="handleUpdate"
      @back="router.back()"
    />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useIssuesStore } from '@/stores/issues'
import type { Issue } from '@/types'
import IssueDetail from '@/components/issue/IssueDetail.vue'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'

const route = useRoute()
const router = useRouter()
const issuesStore = useIssuesStore()

const projectId = computed(() => route.params.projectId as string)
const issueId = computed(() => route.params.issueId as string)

async function loadIssue() {
  if (projectId.value && issueId.value) {
    await issuesStore.fetchIssue(projectId.value, issueId.value)
  }
}

onMounted(loadIssue)
watch(issueId, loadIssue)

async function handleUpdate(data: Partial<Issue>) {
  await issuesStore.updateIssue(projectId.value, issueId.value, data)
}
</script>

<style scoped>
.issue-detail-view {
  height: 100%;
  overflow-y: auto;
}

.loading-state {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100%;
}
</style>
