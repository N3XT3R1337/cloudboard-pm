<template>
  <div class="user-select" ref="wrapperRef">
    <button class="select-trigger" @click="open = !open">
      <template v-if="selectedUser">
        <Avatar :user="selectedUser" :size="20" />
        <span>{{ selectedUser.displayName }}</span>
      </template>
      <span v-else class="placeholder">Unassigned</span>
    </button>
    <div v-if="open" class="select-dropdown">
      <div class="select-option" @click="selectUser(null)">
        <span class="placeholder">Unassigned</span>
      </div>
      <div
        v-for="user in users"
        :key="user.id"
        class="select-option"
        @click="selectUser(user.id)"
      >
        <Avatar :user="user" :size="20" />
        <span>{{ user.displayName }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import type { User } from '@/types'
import { getUsers } from '@/api/teams'
import Avatar from './Avatar.vue'

const props = defineProps<{ value: string | null }>()
const emit = defineEmits<{ update: [value: string | null] }>()

const open = ref(false)
const users = ref<User[]>([])
const wrapperRef = ref<HTMLElement | null>(null)

const selectedUser = computed(() => users.value.find((u) => u.id === props.value))

onMounted(async () => {
  try {
    users.value = await getUsers()
  } catch {
    users.value = []
  }
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => document.removeEventListener('click', handleClickOutside))

function handleClickOutside(e: MouseEvent) {
  if (wrapperRef.value && !wrapperRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

function selectUser(userId: string | null) {
  emit('update', userId)
  open.value = false
}
</script>

<style scoped>
.user-select {
  position: relative;
}

.select-trigger {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 4px 8px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 13px;
  cursor: pointer;
  width: 100%;
}

.select-trigger:hover {
  border-color: var(--color-text-muted);
}

.placeholder {
  color: var(--color-text-muted);
}

.select-dropdown {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  margin-top: 4px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  z-index: 50;
  max-height: 200px;
  overflow-y: auto;
}

.select-option {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 10px;
  cursor: pointer;
  font-size: 13px;
}

.select-option:hover {
  background: var(--color-surface-hover);
}
</style>
