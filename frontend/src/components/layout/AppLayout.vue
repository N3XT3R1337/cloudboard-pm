<template>
  <div class="app-layout">
    <AppHeader @toggle-sidebar="sidebarCollapsed = !sidebarCollapsed" />
    <div class="app-body">
      <AppSidebar :collapsed="sidebarCollapsed" />
      <main class="app-main">
        <BreadcrumbNav />
        <div class="main-content">
          <router-view />
        </div>
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import AppHeader from './AppHeader.vue'
import AppSidebar from './AppSidebar.vue'
import BreadcrumbNav from './BreadcrumbNav.vue'

const sidebarCollapsed = ref(false)
</script>

<style scoped>
.app-layout {
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow: hidden;
}

.app-body {
  display: flex;
  flex: 1;
  overflow: hidden;
}

.app-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.main-content {
  flex: 1;
  overflow: auto;
}
</style>
