<template>
  <div class="dropdown-wrapper" ref="wrapperRef">
    <div @click="toggle">
      <slot></slot>
    </div>
    <div v-if="open" class="dropdown-menu">
      <button
        v-for="(item, index) in items"
        :key="index"
        class="dropdown-item"
        :disabled="item.disabled"
        @click="handleClick(item)"
      >
        {{ item.label }}
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import type { MenuItem } from '@/types'

defineProps<{ items: MenuItem[] }>()

const open = ref(false)
const wrapperRef = ref<HTMLElement | null>(null)

function toggle() {
  open.value = !open.value
}

function handleClick(item: MenuItem) {
  if (item.disabled) return
  item.action()
  open.value = false
}

function handleClickOutside(e: MouseEvent) {
  if (wrapperRef.value && !wrapperRef.value.contains(e.target as Node)) {
    open.value = false
  }
}

onMounted(() => document.addEventListener('click', handleClickOutside))
onUnmounted(() => document.removeEventListener('click', handleClickOutside))
</script>

<style scoped>
.dropdown-wrapper {
  position: relative;
}

.dropdown-menu {
  position: absolute;
  top: 100%;
  right: 0;
  margin-top: 4px;
  min-width: 160px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  z-index: 50;
  padding: 4px;
}

.dropdown-item {
  display: block;
  width: 100%;
  padding: 6px 12px;
  background: transparent;
  border: none;
  border-radius: var(--radius-sm);
  color: var(--color-text);
  font-size: 13px;
  text-align: left;
  cursor: pointer;
}

.dropdown-item:hover {
  background: var(--color-surface-hover);
}

.dropdown-item:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
