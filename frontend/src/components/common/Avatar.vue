<template>
  <div class="avatar" :style="avatarStyle">
    <img v-if="user.avatarUrl" :src="user.avatarUrl" :alt="user.displayName" />
    <span v-else class="initials">{{ initials }}</span>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { User } from '@/types'
import { getInitials } from '@/utils/formatters'

const props = withDefaults(defineProps<{
  user: User
  size?: number
}>(), {
  size: 32
})

const initials = computed(() => getInitials(props.user.displayName))

const avatarStyle = computed(() => ({
  width: props.size + 'px',
  height: props.size + 'px',
  fontSize: Math.max(props.size * 0.4, 10) + 'px'
}))
</script>

<style scoped>
.avatar {
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: var(--color-primary);
  color: white;
  font-weight: 600;
  overflow: hidden;
  flex-shrink: 0;
}

.avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.initials {
  line-height: 1;
}
</style>
