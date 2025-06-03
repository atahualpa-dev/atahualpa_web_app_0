import { createRouter, createWebHistory } from "vue-router";
import DashboardView from "../views/DashboardView.vue";
import LoginView from "../views/LoginView.vue";
import GestionUsuariosView from "../views/GestionUsuariosView.vue";
import api from '../axios.js'

const routes = [
    { path: '/', redirect: '/login' },
    { path: '/login', name: 'login', component: LoginView },
    { path: '/dashboard', name: 'dashboard', component: DashboardView, meta: { requiresAuth: true } },
    {path:'/gestion-usuarios', name:'gestion', component: GestionUsuariosView, meta: { requiresAuth: true }},
]

const router = createRouter({
    history: createWebHistory(),
    routes,
})

router.beforeEach(async (to, from, next) => {
    const requiresAuth = to.matched.some(record => record.meta.requiresAuth)
    const accessToken = localStorage.getItem('access_token')
    const refreshToken = localStorage.getItem('refresh_token')
    if (to.name === 'login') {
        const accessToken = localStorage.getItem('access_token')
        if (accessToken) {
            try {
                await api.post('usuarios/auth/verify/', { token: accessToken })
                return next({ name: 'dashboard' }) // Redirige si ya está autenticado
            } catch (error) {
                // Access inválido, intenta con refresh
                const refreshToken = localStorage.getItem('refresh_token')
                if (refreshToken) {
                    try {
                        const response = await api.post('usuarios/auth/refresh/', { refresh: refreshToken })
                        const newAccess = response.data.access
                        localStorage.setItem('access_token', newAccess)
                        api.defaults.headers.common['Authorization'] = `Bearer ${newAccess}`
                        return next({ name: 'dashboard' })
                    } catch (refreshError) {
                        localStorage.removeItem('access_token')
                        localStorage.removeItem('refresh_token')
                    }
                }
            }
        }
    }
    if (requiresAuth) {
        if (!accessToken) {
            return next({ name: 'login' })
        }
        try {
            await api.post('usuarios/auth/verify/', { token: accessToken })
            return next()
        } catch (error) {
            try {
                const response = await api.post('usuarios/auth/refresh/', { refresh: refreshToken })
                const newAccess = response.data.access
                localStorage.setItem('access_token', newAccess)
                api.defaults.headers.common['Authorization'] = `Bearer ${newAccess}`
                return next()
            } catch (refreshError) {
                localStorage.removeItem('access_token')
                localStorage.removeItem('refresh_token')
                return next({ name: 'login' })
            }
        }
    } else {
        return next()
    }
})

export default router