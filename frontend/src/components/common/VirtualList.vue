<template>
  <div ref="containerRef" class="virtual-list" :style="{ height: containerHeight + 'px' }">
    <div class="virtual-spacer" :style="{ height: totalHeight + 'px' }">
      <div
        v-for="item in visibleItems"
        :key="item.index"
        class="virtual-item"
        :style="item.style"
      >
        <slot :item="getItem(item.index)" :index="item.index"></slot>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, toRef } from 'vue'
import { useVirtualScroll } from '@/composables/useVirtualScroll'

const props = withDefaults(defineProps<{
  items: any[]
  itemHeight: number
  containerHeight?: number
  overscan?: number
}>(), {
  containerHeight: 500,
  overscan: 5
})

const containerRef = ref<HTMLElement | null>(null)
const totalItemsRef = computed(() => props.items.length)

const { visibleItems, totalHeight } = useVirtualScroll(
  containerRef,
  totalItemsRef,
  props.itemHeight,
  props.overscan
)

function getItem(index: number) {
  return props.items[index]
}
</script>

<style scoped>
.virtual-list {
  overflow-y: auto;
  position: relative;
}

.virtual-spacer {
  position: relative;
}

.virtual-item {
  position: absolute;
  width: 100%;
}
</style>
