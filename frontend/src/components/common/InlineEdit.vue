<template>
  <div class="inline-edit" @click="startEdit">
    <div v-if="!editing" class="display-value" :class="{ empty: !value }">
      {{ value || placeholder }}
    </div>
    <template v-else>
      <input
        v-if="mode === 'text'"
        ref="inputRef"
        v-model="editValue"
        type="text"
        class="edit-input"
        @keydown.enter="save"
        @keydown.escape="cancel"
        @blur="save"
      />
      <textarea
        v-else
        ref="inputRef"
        v-model="editValue"
        class="edit-textarea"
        rows="4"
        @keydown.escape="cancel"
        @blur="save"
      ></textarea>
    </template>
  </div>
</template>

<script setup lang="ts">
import { ref, nextTick } from 'vue'

const props = withDefaults(defineProps<{
  value: string
  mode?: 'text' | 'textarea'
  placeholder?: string
}>(), {
  mode: 'text',
  placeholder: 'Click to edit'
})

const emit = defineEmits<{ save: [value: string] }>()

const editing = ref(false)
const editValue = ref('')
const inputRef = ref<HTMLElement | null>(null)

function startEdit() {
  editValue.value = props.value
  editing.value = true
  nextTick(() => {
    inputRef.value?.focus()
  })
}

function save() {
  editing.value = false
  if (editValue.value !== props.value) {
    emit('save', editValue.value)
  }
}

function cancel() {
  editing.value = false
}
</script>

<style scoped>
.inline-edit {
  cursor: text;
}

.display-value {
  padding: 2px 4px;
  border-radius: var(--radius-sm);
  min-height: 1.4em;
  transition: background var(--transition);
}

.display-value:hover {
  background: var(--color-surface-hover);
}

.display-value.empty {
  color: var(--color-text-muted);
}

.edit-input {
  width: 100%;
  padding: 4px 6px;
  background: var(--color-bg);
  border: 1px solid var(--color-primary);
  border-radius: var(--radius-sm);
  color: var(--color-text);
  font-size: inherit;
  font-weight: inherit;
  outline: none;
}

.edit-textarea {
  width: 100%;
  padding: 6px 8px;
  background: var(--color-bg);
  border: 1px solid var(--color-primary);
  border-radius: var(--radius-sm);
  color: var(--color-text);
  font-size: 14px;
  outline: none;
  resize: vertical;
}
</style>
