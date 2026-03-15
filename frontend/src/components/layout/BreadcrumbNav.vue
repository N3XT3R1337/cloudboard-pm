<template>
  <nav v-if="crumbs.length > 0" class="breadcrumb">
    <template v-for="(crumb, index) in crumbs" :key="index">
      <router-link v-if="crumb.to" :to="crumb.to" class="crumb-link">{{ crumb.label }}</router-link>
      <span v-else class="crumb-current">{{ crumb.label }}</span>
      <span v-if="index < crumbs.length - 1" class="separator">/</span>
    </template>
  </nav>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useProjectsStore } from '@/stores/projects'

interface Crumb {
  label: string
  to?: string
}

const route = useRoute()
const projectsStore = useProjectsStore()

const crumbs = computed<Crumb[]>(() => {
  const result: Crumb[] = []
  const projectId = route.params.projectId as string

  if (route.name === 'dashboard') return []

  result.push({ label: 'Home', to: '/' })

  if (route.name === 'projects') {
    result.push({ label: 'Projects' })
    return result
  }

  if (route.name === 'settings') {
    result.push({ label: 'Settings' })
    return result
  }

  if (route.name === 'teams') {
    result.push({ label: 'Teams' })
    return result
  }

  if (projectId) {
    const projectName = projectsStore.currentProject?.name || 'Project'
    result.push({ label: projectName, to: `/projects/${projectId}/board` })

    const viewName = route.name as string
    if (viewName === 'board') result.push({ label: 'Board' })
    else if (viewName === 'backlog') result.push({ label: 'Backlog' })
    else if (viewName === 'sprints') result.push({ label: 'Sprints' })
    else if (viewName === 'issue-detail') result.push({ label: 'Issue' })
    else if (viewName === 'epics') result.push({ label: 'Epics' })
    else if (viewName === 'time-tracking') result.push({ label: 'Time Tracking' })
    else if (viewName === 'analytics') result.push({ label: 'Analytics' })
  }

  return result
})
</script>

<style scoped>
.breadcrumb {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  font-size: 12px;
  border-bottom: 1px solid var(--color-border);
  background: var(--color-bg);
}

.crumb-link {
  color: var(--color-text-muted);
  text-decoration: none;
}

.crumb-link:hover {
  color: var(--color-text);
}

.crumb-current {
  color: var(--color-text-secondary);
}

.separator {
  color: var(--color-text-muted);
}
</style>
