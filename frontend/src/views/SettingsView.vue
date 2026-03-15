<template>
  <div class="settings-view">
    <h2>Settings</h2>
    <div class="settings-sections">
      <div class="settings-section">
        <h3>Profile</h3>
        <form class="settings-form" @submit.prevent="handleUpdateProfile">
          <div class="field">
            <label>Display Name</label>
            <input v-model="profile.displayName" required />
          </div>
          <div class="field">
            <label>Email</label>
            <input v-model="profile.email" type="email" required />
          </div>
          <div class="field">
            <label>Username</label>
            <input v-model="profile.username" required />
          </div>
          <button type="submit" class="btn-primary" :disabled="saving">
            {{ saving ? 'Saving...' : 'Save Changes' }}
          </button>
        </form>
      </div>
      <div class="settings-section">
        <h3>Danger Zone</h3>
        <button class="btn-danger" @click="handleLogout">Sign Out</button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import * as authApi from '@/api/auth'

const router = useRouter()
const authStore = useAuthStore()
const saving = ref(false)

const profile = reactive({
  displayName: '',
  email: '',
  username: ''
})

onMounted(() => {
  if (authStore.user) {
    profile.displayName = authStore.user.displayName
    profile.email = authStore.user.email
    profile.username = authStore.user.username
  }
})

async function handleUpdateProfile() {
  saving.value = true
  try {
    const updated = await authApi.updateProfile(profile)
    authStore.user = updated
  } finally {
    saving.value = false
  }
}

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.settings-view {
  padding: 32px;
  max-width: 600px;
}

.settings-view h2 {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 32px;
}

.settings-sections {
  display: flex;
  flex-direction: column;
  gap: 32px;
}

.settings-section {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 24px;
}

.settings-section h3 {
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 20px;
}

.settings-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.field label {
  font-size: 14px;
  font-weight: 500;
  color: var(--color-text-secondary);
}

.field input {
  padding: 8px 12px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 14px;
  outline: none;
}

.field input:focus {
  border-color: var(--color-primary);
}

.btn-primary {
  padding: 8px 16px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 14px;
  font-weight: 600;
  align-self: flex-start;
}

.btn-primary:hover:not(:disabled) {
  background: var(--color-primary-dark);
}

.btn-primary:disabled {
  opacity: 0.6;
}

.btn-danger {
  padding: 8px 16px;
  background: var(--color-danger);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 14px;
  font-weight: 600;
}

.btn-danger:hover {
  opacity: 0.9;
}
</style>
