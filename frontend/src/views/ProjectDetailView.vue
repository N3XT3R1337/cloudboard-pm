<template>
  <div class="project-detail">
    <div v-if="projectsStore.loading && !projectsStore.currentProject" class="loading-state">
      <LoadingSpinner />
    </div>
    <template v-else>
      <router-view />
    </template>
  </div>
</template>

<script setup lang="ts">
import { onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useProjectsStore } from '@/stores/projects'
import { useWebSocketStore } from '@/stores/websocket'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'

const route = useRoute()
const projectsStore = useProjectsStore()
const wsStore = useWebSocketStore()

function loadProject() {
  const projectId = route.params.projectId as string
  if (projectId) {
    projectsStore.fetchProject(projectId)
    wsStore.connect(projectId)
  }
}

onMounted(loadProject)

watch(() => route.params.projectId, (newId, oldId) => {
  if (newId && newId !== oldId) {
    wsStore.disconnect()
    loadProject()
  }
})
</script>

<style scoped>
.project-detail {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.loading-state {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100%;
}
</style>
