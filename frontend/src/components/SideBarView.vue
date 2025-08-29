<template>
    <div v-if="abrirSalirVentana" id="overlay" class="fixed inset-0 bg-black opacity-50 w-full h-full z-50"></div>
    <div v-if="abrirSalirVentana" id="salir-ventana" class="fixed top-1/4 md:top-1/3 left-1/2 
        transform -translate-x-1/2 -translate-y-1/2 p-4 rounded-md bg-white z-50">
        <p class="font-bold">¿Está seguro que desea salir?</p>
        <div class="flex justify-end gap-2 md:gap-4 mt-4 flex-wrap">
            <button class="text-red-500 font-medium" @click="logout">Si</button>
            <button @click="abrirSalirVentana = false">No</button>
        </div>
    </div>
    <aside class="hidden md:flex fixed top-0 left-0 h-full w-3/12 lg:w-1/5 bg-sky-800 rounded-r-xl
            text-white flex-col px-4 py-6 shadow-lg z-10 overflow-y-auto transition-all duration-300 ease-in"
        aria-label="Menú principal">
        <header class="flex flex-col items-center mb-4">
            <router-link to="/inicio">
                <img :src="logoImage" alt="Escudo Unidad Educativa Fiscal Atahualpa"
                    class="w-24 h-24 rounded-xl object-cover p-1" />
            </router-link>
            <router-link to="/inicio">
                <h1 class="mt-4 text-xl font-semibold tracking-wide text-center">Atahualpa EDU</h1>
            </router-link>
            <p class="mt-3 md:mt-5 text-sm font-semibold bg-sky-700 px-2.5 py-0.5 rounded-lg flex items-center gap-1.5 hover:cursor-pointer hover:bg-sky-600" @click="openUpdateUserInfo = true">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24"
                    stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                        d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                </svg>
                {{ userStore.username }}
            </p>
            <p class="mt-2 text-xs font-medium bg-sky-700 px-2.5 py-1 rounded-lg flex items-center gap-1.5"
                v-if="userStore.email">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-3.5 w-3.5" fill="none" viewBox="0 0 24 24"
                    stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                        d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                </svg>
                {{ userStore.email }}
            </p>
        </header>

        <nav class="flex-1">
            <ul class="space-y-6">
                <li v-for="(menu, index) in menusActivos" :key="index">
                    <details open>
                        <summary class="details-summary relative min-w-4/5 text-xs flex items-center gap-2">
                            <span v-html="getMenuIcon(menu.title)" class="flex-shrink-0"></span>
                            {{ menu.title }}
                            <span class="details-summary-chevron ml-auto transition-transform duration-200">
                                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20"
                                    fill="currentColor">
                                    <path fill-rule="evenodd"
                                        d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z"
                                        clip-rule="evenodd" />
                                </svg>
                            </span>
                        </summary>
                        <ul class="mt-2 ml-2 space-y-2">
                            <router-link v-for="(item, itemIndex) in menu.items" :to="item.url" :key="itemIndex"
                                class="menu-item flex items-center gap-2">
                                <span v-html="getMenuItemIcon(item.name)" class="flex-shrink-0"></span>
                                {{ item.name }}
                            </router-link>
                        </ul>
                    </details>
                    <hr class="my-4 border-sky-600">
                </li>
            </ul>
        </nav>
        <button class="flex mx-auto hover:scale-105 items-center justify-center gap-1 mt-1 md:mt-3 hover:text-red-400"
            @click="abrirSalirVentana = true">
            <span class="font-medium text-base md:text-lg">Salir</span>
            <svg xmlns="http://www.w3.org/2000/svg" class="h-7 w-7" viewBox="0 0 20 20" fill="currentColor">
                <path fill-rule="evenodd"
                    d="M3 3a1 1 0 00-1 1v12a1 1 0 102 0V4a1 1 0 00-1-1zm10.293 9.293a1 1 0 001.414 1.414l3-3a1 1 0 000-1.414l-3-3a1 1 0 10-1.414 1.414L14.586 9H7a1 1 0 100 2h7.586l-1.293 1.293z"
                    clip-rule="evenodd" />
            </svg>
        </button>

    </aside>

    <!--Para móviles-->
    <header class="md:hidden sticky top-0 z-20 bg-sky-800">
        <nav class="relative flex justify-between items-center text-white p-3 shadow-md">
            <div class="flex items-center gap-3">
                <router-link to="/inicio">
                    <img :src="logoImage" alt="Escudo Unidad Educativa Fiscal Atahualpa"
                        class="w-10 h-10 object-cover rounded-lg border" />
                </router-link>
                <h2 class="text-sm font-medium">Atahualpa EDU</h2>
            </div>
            <button aria-label="Abrir menú" class="p-1 rounded-md hover:bg-sky-700 transition-colors"
                @click="menuOpen = !menuOpen">
                <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6" fill="none" viewBox="0 0 24 24"
                    stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
                </svg>
            </button>
        </nav>
    </header>

    <div v-if="menuOpen" class="fixed inset-0 z-10 flex">
        <div class="absolute inset-0 bg-black opacity-50" @click="menuOpen = false"></div>

        <div class="relative w-4/5 max-w-xs h-full bg-sky-800 text-white shadow-xl 
                transform transition-transform duration-300 ease-in">
            <div class="p-4 border-b border-sky-700 flex items-center gap-3">
                <img :src="logoImage" alt="Escudo Unidad Educativa Fiscal Atahualpa"
                    class="w-10 h-10 object-cover rounded-lg border" />
                <h2 class="text-base font-medium tracking-wide">Atahualpa EDU</h2>
                
            </div>

            <div class="overflow-y-auto h-[calc(100%-60px)]">
                <p class="mt-3 md:mt-5 text-sm font-semibold bg-sky-700 px-2.5 py-0.5 rounded-lg flex items-center gap-1.5">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24"
                    stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                        d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                </svg>
                {{ userStore.username }}
            </p>
            <p class="mt-2 text-xs font-medium bg-sky-700 px-2.5 py-1 rounded-lg flex items-center gap-1.5"
                v-if="userStore.email">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-3.5 w-3.5" fill="none" viewBox="0 0 24 24"
                    stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                        d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                </svg>
                {{ userStore.email }}
            </p>
                <ul class="space-y-1 p-2">
                    <li v-for="(menu, index) in menusActivos" :key="index" class="mb-2">
                        <details class="group" open>
                            <summary class="details-summary-mobile flex justify-between items-center px-3 py-3">
                                <div class="flex items-center gap-2">
                                    <span v-html="getMenuIcon(menu.title)" class="flex-shrink-0"></span>
                                    <span>{{ menu.title }}</span>
                                </div>
                                <svg xmlns="http://www.w3.org/2000/svg"
                                    class="w-5 h-5 object-contain transform group-open:rotate-180 transition-transform"
                                    viewBox="0 0 20 20" fill="currentColor">
                                    <path fill-rule="evenodd"
                                        d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z"
                                        clip-rule="evenodd" />
                                </svg>
                            </summary>
                            <ul class="mt-1 ml-4 space-y-1">
                                <li v-for="(item, itemIndex) in menu.items" :key="itemIndex"
                                    class="menu-item-mobile px-3 py-2 flex items-center gap-2">
                                    <span v-html="getMenuItemIcon(item.name)" class="flex-shrink-0"></span>
                                    <router-link :to="item.url">{{ item.name }} </router-link>
                                </li>
                            </ul>
                        </details>
                        <hr class="border-sky-700 my-1">
                    </li>
                </ul>
                <button
                    class="flex mx-auto hover:scale-105 items-center justify-center gap-1 mt-2 md:mt-3 hover:text-red-400"
                    @click="abrirSalirVentana = true">
                    <span class="font-medium text-base md:text-lg">Salir</span>
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-7 w-7" viewBox="0 0 20 20" fill="currentColor">
                        <path fill-rule="evenodd"
                            d="M3 3a1 1 0 00-1 1v12a1 1 0 102 0V4a1 1 0 00-1-1zm10.293 9.293a1 1 0 001.414 1.414l3-3a1 1 0 000-1.414l-3-3a1 1 0 10-1.414 1.414L14.586 9H7a1 1 0 100 2h7.586l-1.293 1.293z"
                            clip-rule="evenodd" />
                    </svg>
                </button>
            </div>

        </div>

    </div>

    <div v-if="openUpdateUserInfo"  class="absolute inset-0 z-40 bg-black bg-opacity-50 flex items-center justify-center">
        <PerfilUsuarioView
        @closeForm="openUpdateUserInfo = false" />
    </div>

</template>

<script setup>
import { computed, ref } from 'vue';
import LogoImg from '../assets/logo.jpg';
import { useUserStore } from '../stores/userStore.js';
import authService from '../services/auth.js';
import PerfilUsuarioView from '../views/PerfilUsuarioView.vue';
const userStore = useUserStore();
const logoImage = ref(LogoImg);
const menuOpen = ref(false);
const abrirSalirVentana = ref(false);
const openUpdateUserInfo = ref(false);

const menuItems = ref([
    {
        title: "Super Usuario",
        items: [
            { name: "Usuarios", url: "/gestion-usuarios" },
            { name: "Periodos lectivos", url: "/gestion-periodos-lectivos" },
        ],
        activo: false,
    },
    {
        title: "Administrativo",
        items: [
            { name: "Registro de información", url: "/registros-academicos" },
            { name: "Horarios distributivos", url: "/horarios-distributivos" },
            { name: "Justificaciones de asistencia", url: "/justificaciones-asistencia" },
        ],
        activo: false
    },
    {
        title: "Docente",
        items: [
            { name: "Historial de asistencia", url: "/historial-asistencia" },
            { name: "Consulta de horarios", url: "/mi-horario" },
        ],
        activo: false
    },
    {
        title: "General",
        items: [
            { name: "Notificaciones", url: "/notificaciones" },],
        activo: false
    }
]);

const getMenuIcon = (title) => {
    const icons = {
        "Super Usuario": `<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M11.49 3.17c-.38-1.56-2.6-1.56-2.98 0a1.532 1.532 0 01-2.286.948c-1.372-.836-2.942.734-2.106 2.106.54.886.061 2.042-.947 2.287-1.561.379-1.561 2.6 0 2.978a1.532 1.532 0 01.947 2.287c-.836 1.372.734 2.942 2.106 2.106a1.532 1.532 0 012.287.947c.379 1.561 2.6 1.561 2.978 0a1.533 1.533 0 012.287-.947c1.372.836 2.942-.734 2.106-2.106a1.533 1.533 0 01.947-2.287c1.561-.379 1.561-2.6 0-2.978a1.532 1.532 0 01-.947-2.287c.836-1.372-.734-2.942-2.106-2.106a1.532 1.532 0 01-2.287-.947zM10 13a3 3 0 100-6 3 3 0 000 6z" clip-rule="evenodd" />
        </svg>`,
        "Administrativo": `<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M4 4a2 2 0 012-2h4.586A2 2 0 0112 2.586L15.414 6A2 2 0 0116 7.414V16a2 2 0 01-2 2H6a2 2 0 01-2-2V4zm2 6a1 1 0 011-1h6a1 1 0 110 2H7a1 1 0 01-1-1zm1 3a1 1 0 100 2h6a1 1 0 100-2H7z" clip-rule="evenodd" />
        </svg>`,
        "Docente": `<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
            <path d="M10 12a2 2 0 100-4 2 2 0 000 4z" />
            <path fill-rule="evenodd" d="M.458 10C1.732 5.943 5.522 3 10 3s8.268 2.943 9.542 7c-1.274 4.057-5.064 7-9.542 7S1.732 14.057.458 10zM14 10a4 4 0 11-8 0 4 4 0 018 0z" clip-rule="evenodd" />
        </svg>`,
        "General": `<svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd" />
        </svg>`
    };
    return icons[title] || '';
};

const getMenuItemIcon = (name) => {
    const icons = {
        "Usuarios": `<svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path d="M13 6a3 3 0 11-6 0 3 3 0 016 0zM18 8a2 2 0 11-4 0 2 2 0 014 0zM14 15a4 4 0 00-8 0v3h8v-3zM6 8a2 2 0 11-4 0 2 2 0 014 0zM16 18v-3a5.972 5.972 0 00-.75-2.906A3.005 3.005 0 0119 15v3h-3zM4.75 12.094A5.973 5.973 0 004 15v3H1v-3a3 3 0 013.75-2.906z" />
        </svg>`,
        "Periodos lectivos": `<svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clip-rule="evenodd" />
        </svg>`,
        "Registro de información": `<svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd" />
        </svg>`,
        "Horarios distributivos": `<svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd" />
        </svg>`,
        "Justificaciones de asistencia": `<svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd" />
        </svg>`,
        "Historial de asistencia": `<svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clip-rule="evenodd" />
        </svg>`,
        "Consulta de horarios": `<svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd" />
        </svg>`,
        "Notificaciones": `<svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
            <path d="M10 2a6 6 0 00-6 6v3.586l-.707.707A1 1 0 004 14h12a1 1 0 00.707-1.707L16 11.586V8a6 6 0 00-6-6zM10 18a3 3 0 01-3-3h6a3 3 0 01-3 3z" />
        </svg>`
    };
    return icons[name] || '';
};

const menusActivos = computed(() => {
    return menuItems.value.map(menu => {
        const esActivo = userStore.groups.includes(menu.title.toLowerCase());
        return { ...menu, activo: esActivo };
    }).filter(menu => menu.activo);
});

const logout = async () => {
    await authService.logout();
    window.localStorage.clear();
    userStore.clearUser();
    window.location.reload();
}

</script>

<style scoped>
.details-summary {
    @apply font-medium hover:cursor-pointer hover:bg-sky-700 select-none transition-all duration-200 ease-in px-3 rounded-sm py-2 text-base flex;
}

.details-summary-mobile {
    @apply font-medium hover:cursor-pointer hover:bg-sky-700 select-none transition-all duration-200 ease-in rounded-sm text-sm list-none;
}

.menu-item {
    @apply px-3 py-1 rounded-sm hover:bg-sky-700 transition-colors duration-150 cursor-pointer text-sm;
}

.menu-item-mobile {
    @apply rounded-sm hover:bg-sky-700 transition-colors duration-150 cursor-pointer text-sm;
}

details[open] summary {
    @apply mb-2;
}

details[open] .details-summary-chevron {
    transform: rotate(180deg);
}

aside::-webkit-scrollbar {
    width: 7px;
}

aside::-webkit-scrollbar-thumb {
    @apply bg-white rounded-full;
}
</style>