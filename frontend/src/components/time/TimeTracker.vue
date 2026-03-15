<template>
  <div class="time-tracker">
    <div v-if="!tracking" class="tracker-idle">
      <button class="btn-start" @click="startTracking">Start Timer</button>
    </div>
    <div v-else class="tracker-active">
      <span class="timer-display">{{ formattedTime }}</span>
      <button class="btn-stop" @click="stopTracking">Stop</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onUnmounted } from 'vue'

defineProps<{ projectId: string }>()

const tracking = ref(false)
const startTime = ref<number>(0)
const elapsed = ref(0)
let timer: ReturnType<typeof setInterval> | null = null

const formattedTime = computed(() => {
  const total = elapsed.value
  const hours = Math.floor(total / 3600)
  const minutes = Math.floor((total % 3600) / 60)
  const seconds = total % 60
  return `${String(hours).padStart(2, '0')}:${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`
})

function startTracking() {
  tracking.value = true
  startTime.value = Date.now()
  elapsed.value = 0
  timer = setInterval(() => {
    elapsed.value = Math.floor((Date.now() - startTime.value) / 1000)
  }, 1000)
}

function stopTracking() {
  tracking.value = false
  if (timer) {
    clearInterval(timer)
    timer = null
  }
}

onUnmounted(() => {
  if (timer) clearInterval(timer)
})
</script>

<style scoped>
.time-tracker {
  display: flex;
  align-items: center;
}

.tracker-active {
  display: flex;
  align-items: center;
  gap: 10px;
}

.timer-display {
  font-size: 16px;
  font-weight: 700;
  font-variant-numeric: tabular-nums;
  color: var(--color-primary);
}

.btn-start {
  padding: 6px 14px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 600;
}

.btn-start:hover {
  background: var(--color-primary-dark);
}

.btn-stop {
  padding: 6px 14px;
  background: var(--color-danger);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 13px;
  font-weight: 600;
}

.btn-stop:hover {
  opacity: 0.9;
}
</style>
