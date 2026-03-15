<template>
  <Teleport to="body">
    <div
      v-if="visible"
      class="context-menu"
      :style="{ left: x + 'px', top: y + 'px' }"
      @click.stop
    >
      <template v-for="(item, index) in items" :key="index">
        <div v-if="item.separator" class="menu-separator"></div>
        <button
          v-else
          class="menu-item"
          :class="{ disabled: item.disabled, active: index === activeIndex }"
          :disabled="item.disabled"
          @click="handleClick(item)"
        >
          <span v-if="item.icon" class="menu-icon">{{ item.icon }}</span>
          <span>{{ item.label }}</span>
        </button>
      </template>
    </div>
  </Teleport>
</template>

<script setup lang="ts">
import type { MenuItem } from '@/types'

defineProps<{
  visible: boolean
  x: number
  y: number
  items: MenuItem[]
  activeIndex: number
}>()

const emit = defineEmits<{ close: [] }>()

function handleClick(item: MenuItem) {
  if (item.disabled) return
  item.action()
  emit('close')
}
</script>

<style scoped>
.context-menu {
  position: fixed;
  z-index: 1000;
  min-width: 160px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  padding: 4px;
}

.menu-item {
  display: flex;
  align-items: center;
  gap: 8px;
  width: 100%;
  padding: 6px 10px;
  background: transparent;
  border: none;
  border-radius: var(--radius-sm);
  color: var(--color-text);
  font-size: 13px;
  cursor: pointer;
  text-align: left;
}

.menu-item:hover,
.menu-item.active {
  background: var(--color-surface-hover);
}

.menu-item.disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.menu-icon {
  width: 16px;
  text-align: center;
  font-size: 14px;
}

.menu-separator {
  height: 1px;
  background: var(--color-border);
  margin: 4px 0;
}
</style>
