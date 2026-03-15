import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes: RouteRecordRaw[] = [
  {
    path: '/login',
    name: 'login',
    component: () => import('@/views/LoginView.vue'),
    meta: { guest: true }
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('@/views/RegisterView.vue'),
    meta: { guest: true }
  },
  {
    path: '/',
    component: () => import('@/components/layout/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'dashboard',
        component: () => import('@/views/DashboardView.vue')
      },
      {
        path: 'projects',
        name: 'projects',
        component: () => import('@/views/ProjectsView.vue')
      },
      {
        path: 'settings',
        name: 'settings',
        component: () => import('@/views/SettingsView.vue')
      },
      {
        path: 'teams',
        name: 'teams',
        component: () => import('@/views/TeamView.vue')
      },
      {
        path: 'projects/:projectId',
        name: 'project-detail',
        component: () => import('@/views/ProjectDetailView.vue'),
        children: [
          {
            path: 'board/:boardId?',
            name: 'board',
            component: () => import('@/views/BoardView.vue')
          },
          {
            path: 'backlog',
            name: 'backlog',
            component: () => import('@/views/BacklogView.vue')
          },
          {
            path: 'sprints/:sprintId?',
            name: 'sprints',
            component: () => import('@/views/SprintView.vue')
          },
          {
            path: 'issues/:issueId',
            name: 'issue-detail',
            component: () => import('@/views/IssueDetailView.vue')
          },
          {
            path: 'epics',
            name: 'epics',
            component: () => import('@/views/EpicsView.vue')
          },
          {
            path: 'time-tracking',
            name: 'time-tracking',
            component: () => import('@/views/TimeTrackingView.vue')
          },
          {
            path: 'analytics',
            name: 'analytics',
            component: () => import('@/views/AnalyticsView.vue')
          }
        ]
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, _from, next) => {
  const authStore = useAuthStore()

  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next({ name: 'login', query: { redirect: to.fullPath } })
  } else if (to.meta.guest && authStore.isAuthenticated) {
    next({ name: 'dashboard' })
  } else {
    next()
  }
})

export default router
