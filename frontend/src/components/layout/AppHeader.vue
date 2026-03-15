<template>
  <header class="app-header">
    <div class="header-left">
      <button class="menu-toggle" @click="$emit('toggle-sidebar')">
        <span class="hamburger"></span>
      </button>
      <router-link to="/" class="logo">CloudBoard PM</router-link>
    </div>
    <div class="header-center">
      <SearchBar />
    </div>
    <div class="header-right">
      <div class="ws-indicator" :class="{ connected: wsStore.connected }"></div>
      <DropdownMenu :items="userMenuItems">
        <button class="user-btn">
          <Avatar v-if="authStore.user" :user="authStore.user" :size="28" />
          <span class="user-name">{{ authStore.user?.displayName }}</span>
        </button>
      </DropdownMenu>
    </div>
  </header>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useWebSocketStore } from '@/stores/websocket'
import type { MenuItem } from '@/types'
import SearchBar from '@/components/common/SearchBar.vue'
import Avatar from '@/components/common/Avatar.vue'
import DropdownMenu from '@/components/common/DropdownMenu.vue'

defineEmits<{ 'toggle-sidebar': [] }>()

const router = useRouter()
const authStore = useAuthStore()
const wsStore = useWebSocketStore()

const userMenuItems: MenuItem[] = [
  { label: 'Settings', action: () => router.push('/settings') },
  { label: 'Sign Out', action: () => { authStore.logout(); router.push('/login') } }
]
</script>

<style scoped>
.app-header {
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
  flex-shrink: 0;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.menu-toggle {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  background: transparent;
  border: none;
  border-radius: var(--radius-sm);
  cursor: pointer;
}

.menu-toggle:hover {
  background: var(--color-surface-hover);
}

.hamburger {
  display: block;
  width: 16px;
  height: 2px;
  background: var(--color-text-secondary);
  position: relative;
}

.hamburger::before,
.hamburger::after {
  content: '';
  display: block;
  width: 16px;
  height: 2px;
  background: var(--color-text-secondary);
  position: absolute;
}

.hamburger::before {
  top: -5px;
}

.hamburger::after {
  top: 5px;
}

.logo {
  font-size: 15px;
  font-weight: 700;
  color: var(--color-primary);
  text-decoration: none;
}

.header-center {
  flex: 1;
  max-width: 480px;
  margin: 0 24px;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

.ws-indicator {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--color-text-muted);
}

.ws-indicator.connected {
  background: var(--color-success);
}

.user-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 4px 8px;
  background: transparent;
  border: none;
  border-radius: var(--radius-md);
  color: var(--color-text);
  cursor: pointer;
}

.user-btn:hover {
  background: var(--color-surface-hover);
}

.user-name {
  font-size: 13px;
  font-weight: 500;
}
</style>
