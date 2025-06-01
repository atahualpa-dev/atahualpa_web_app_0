import { createRouter, createWebHistory } from "vue-router";
import DashboardView from "../components/DashboardView.vue";
import LoginView from "../components/LoginView.vue";

const routes =[
    {path:'/login', name:'login', component: LoginView},
    {path:'/dashboard', name:'dashboard', component: DashboardView}
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router