<template>
  <div class="register-page">
    <div class="register-card">
      <div class="register-header">
        <h1>CloudBoard PM</h1>
        <p>Create your account</p>
      </div>
      <form class="register-form" @submit.prevent="handleSubmit">
        <div class="field">
          <label for="displayName">Display Name</label>
          <input id="displayName" v-model="displayName" type="text" placeholder="John Doe" required />
        </div>
        <div class="field">
          <label for="username">Username</label>
          <input id="username" v-model="username" type="text" placeholder="johndoe" required />
        </div>
        <div class="field">
          <label for="email">Email</label>
          <input id="email" v-model="email" type="email" placeholder="you@example.com" required />
        </div>
        <div class="field">
          <label for="password">Password</label>
          <input id="password" v-model="password" type="password" placeholder="Min 8 characters" required minlength="8" />
        </div>
        <p v-if="authStore.error" class="error">{{ authStore.error }}</p>
        <button type="submit" class="btn-primary" :disabled="authStore.loading">
          {{ authStore.loading ? 'Creating account...' : 'Create Account' }}
        </button>
      </form>
      <p class="login-link">
        Already have an account? <router-link to="/login">Sign in</router-link>
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const displayName = ref('')
const username = ref('')
const email = ref('')
const password = ref('')

async function handleSubmit() {
  try {
    await authStore.register({
      displayName: displayName.value,
      username: username.value,
      email: email.value,
      password: password.value
    })
    router.push('/')
  } catch {
  }
}
</script>

<style scoped>
.register-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-bg);
  padding: 20px;
}

.register-card {
  width: 100%;
  max-width: 400px;
  background: var(--color-surface);
  border-radius: var(--radius-xl);
  padding: 40px;
  border: 1px solid var(--color-border);
}

.register-header {
  text-align: center;
  margin-bottom: 32px;
}

.register-header h1 {
  font-size: 24px;
  font-weight: 700;
  color: var(--color-primary);
  margin-bottom: 8px;
}

.register-header p {
  color: var(--color-text-secondary);
}

.register-form {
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
  padding: 10px 12px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  font-size: 14px;
  outline: none;
  transition: border-color var(--transition);
}

.field input:focus {
  border-color: var(--color-primary);
}

.error {
  color: var(--color-danger);
  font-size: 13px;
}

.btn-primary {
  padding: 10px 16px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-md);
  font-size: 14px;
  font-weight: 600;
  transition: background var(--transition);
}

.btn-primary:hover:not(:disabled) {
  background: var(--color-primary-dark);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.login-link {
  text-align: center;
  margin-top: 24px;
  font-size: 14px;
  color: var(--color-text-secondary);
}
</style>
