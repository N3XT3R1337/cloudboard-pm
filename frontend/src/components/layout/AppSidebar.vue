<template>
  <aside class="sidebar" :class="{ collapsed }">
    <nav class="sidebar-nav">
      <router-link to="/" class="nav-item">
        <span class="nav-icon">&#9632;</span>
        <span v-if="!collapsed" class="nav-label">Dashboard</span>
      </router-link>
      <router-link to="/projects" class="nav-item">
        <span class="nav-icon">&#9654;</span>
        <span v-if="!collapsed" class="nav-label">Projects</span>
      </router-link>
      <router-link to="/teams" class="nav-item">
        <span class="nav-icon">&#9830;</span>
        <span v-if="!collapsed" class="nav-label">Teams</span>
      </router-link>
    </nav>
    <div v-if="projectsStore.currentProject && !collapsed" class="project-nav">
      <div class="project-nav-header">
        <span class="project-key">{{ projectsStore.currentProject.key }}</span>
        <span class="project-name">{{ projectsStore.currentProject.name }}</span>
      </div>
      <router-link :to="`/projects/${projectsStore.currentProject.id}/board`" class="nav-item">
        <span class="nav-icon">&#9639;</span>
        <span class="nav-label">Board</span>
      </router-link>
      <router-link :to="`/projects/${projectsStore.currentProject.id}/backlog`" class="nav-item">
        <span class="nav-icon">&#9776;</span>
        <span class="nav-label">Backlog</span>
      </router-link>
      <router-link :to="`/projects/${projectsStore.currentProject.id}/sprints`" class="nav-item">
        <span class="nav-icon">&#8634;</span>
        <span class="nav-label">Sprints</span>
      </router-link>
      <router-link :to="`/projects/${projectsStore.currentProject.id}/epics`" class="nav-item">
        <span class="nav-icon">&#9733;</span>
        <span class="nav-label">Epics</span>
      </router-link>
      <router-link :to="`/projects/${projectsStore.currentProject.id}/time-tracking`" class="nav-item">
        <span class="nav-icon">&#9200;</span>
        <span class="nav-label">Time</span>
      </router-link>
      <router-link :to="`/projects/${projectsStore.currentProject.id}/analytics`" class="nav-item">
        <span class="nav-icon">&#9650;</span>
        <span class="nav-label">Analytics</span>
      </router-link>
    </div>
  </aside>
</template>

<script setup lang="ts">
import { useProjectsStore } from '@/stores/projects'

defineProps<{ collapsed: boolean }>()

const projectsStore = useProjectsStore()
</script>

<style scoped>
.sidebar {
  width: 220px;
  background: var(--color-surface);
  border-right: 1px solid var(--color-border);
  display: flex;
  flex-direction: column;
  overflow-y: auto;
  flex-shrink: 0;
  transition: width var(--transition);
}

.sidebar.collapsed {
  width: 48px;
}

.sidebar-nav {
  padding: 8px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 10px;
  color: var(--color-text-secondary);
  text-decoration: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 500;
  transition: background var(--transition), color var(--transition);
}

.nav-item:hover {
  background: var(--color-surface-hover);
  color: var(--color-text);
}

.nav-item.router-link-active {
  background: rgba(99, 102, 241, 0.15);
  color: var(--color-primary);
}

.nav-icon {
  width: 18px;
  text-align: center;
  font-size: 12px;
  flex-shrink: 0;
}

.nav-label {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.project-nav {
  padding: 8px;
  border-top: 1px solid var(--color-border);
  margin-top: 8px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.project-nav-header {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 10px;
  margin-bottom: 4px;
}

.project-key {
  font-size: 11px;
  font-weight: 600;
  color: var(--color-primary);
  background: rgba(99, 102, 241, 0.15);
  padding: 1px 6px;
  border-radius: var(--radius-sm);
}

.project-name {
  font-size: 13px;
  font-weight: 600;
  color: var(--color-text);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>
