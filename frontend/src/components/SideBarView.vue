<template>
    <aside class="hidden md:flex fixed top-0 left-0 h-full md:w-2/6 lg:w-1/5 bg-sky-800 rounded-r-xl
            text-white flex-col px-4 py-6 shadow-lg z-10 overflow-y-auto transition-all duration-300 ease-in"
        aria-label="Menú principal">
        <header class="flex flex-col items-center mb-8">
            <router-link to="/dashboard"><img :src="logoImage" alt="Escudo Unidad Educativa Fiscal Atahualpa"
                class="w-24 h-24 rounded-xl object-cover p-1"/>
            </router-link>
            <h1 class="mt-4 text-xl font-medium tracking-wide text-center">Atahualpa System</h1>
        </header>

        <nav class="flex-1">
            <ul class="space-y-6">
                <li v-for="(menu, index) in menusActivos" :key="index">
                    <details open>
                        <summary class="details-summary relative min-w-4/5 text-lg">
                            <router-link to="/dashboard"></router-link>
                            <img :src="dropdownIcon" alt="icono desplegable"
                                class="w-6 h-6 object-contain absolute right-0 top-1/2 transform -translate-y-1/2">
                            {{ menu.title }}
                        </summary>
                        <ul class="mt-2 ml-2 space-y-2">
                            <li v-for="(item, itemIndex) in menu.items" :key="itemIndex" class="menu-item">
                                <router-link :to="item.url">{{ item.name }} </router-link>
                            </li>
                        </ul>
                    </details>
                    <hr class="my-4">
                </li>
            </ul>
        </nav>
    </aside>

    <!--Para móviles-->
    <header class="md:hidden sticky top-0 z-20 bg-sky-800">
        <nav class="relative flex justify-between items-center text-white p-3 shadow-md">
            <div class="flex items-center gap-3">
                <router-link to="/dashboard">
                    <img :src="logoImage" alt="Escudo Unidad Educativa Fiscal Atahualpa"
                    class="w-10 h-10 object-cover rounded-lg border" />
                </router-link>
                <h2 class="text-sm font-medium">Atahualpa System</h2>
            </div>
            <button aria-label="Abrir menú" class="p-1 rounded-md hover:bg-sky-700 transition-colors"
                @click="menuOpen = !menuOpen">
                <img :src="menuIconImage" alt="Icono menú" class="w-6 h-6" />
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
                <h2 class="text-lg font-medium tracking-wide">Atahualpa System</h2>
            </div>

            <div class="overflow-y-auto h-[calc(100%-60px)]">
                <ul class="space-y-1 p-2">
                    <li v-for="(menu, index) in menusActivos" :key="index" class="mb-2">
                        <details class="group">
                            <summary class="details-summary-mobile flex justify-between items-center px-3 py-3">
                                <span>{{ menu.title }}</span>
                                <img :src="dropdownIcon" alt="icono desplegable"
                                    class="w-5 h-5 object-contain transform group-open:rotate-180 transition-transform" />
                            </summary>
                            <ul class="mt-1 ml-4 space-y-1">
                                <li v-for="(item, itemIndex) in menu.items" :key="itemIndex"
                                    class="menu-item-mobile px-3 py-2">
                                    <router-link :to="item.url">{{ item.name }} </router-link>
                                </li>
                            </ul>
                        </details>
                        <hr class="border-sky-700 my-1">
                    </li>
                </ul>
            </div>
        </div>
    </div>

</template>
<script setup>
import { computed, watchEffect, ref } from 'vue';
import LogoImg from '../assets/logo.jpg';
import MenuIcon from '../assets/icons/menu-icon.ico';
import DropdownIcon from '../assets/icons/dropdown-icon.ico';
import { useUserStore } from '../stores/userStore.js';
import router from '../router/index.js';
const userStore = useUserStore();
const logoImage = ref(LogoImg);
const menuIconImage = ref(MenuIcon);
const dropdownIcon = ref(DropdownIcon);
const menuOpen = ref(false);

const menuItems = ref([
    {
        title: "Super Usuario",
        items: [
            {name:"Usuarios", url:"/gestion-usuarios"},
            {name:"Periodos lectivos", url:"/"},
        ],
        activo: false,
    },
    {
        title: "Administrativo",
        items: [
            {name:"Registro de información", url:"/"}, 
            {name:"Horarios distributivos", url:"/"}, 
            {name:"Solicitudes de permisos de docentes", url:"/"}, 
            {name:"Justificaciones de asistencia", url:"/"}, 
        ],
        activo: false
    },
    {
        title: "Docente",
        items: [
            {name:"Asistencia estudiantil", url:"/"}, 
            {name:"Consulta de horarios", url:"/"}, 
            {name:"Solicitudes de permiso", url:"/"}, 
        ],
        activo: false
    },
    {
        title: "General",
        items: [
            {name:"Notificaciones", url:"/"}, ],
        activo: false
    }
]);

const menusActivos = computed(() => {
    return menuItems.value.map(menu => {
        const esActivo = userStore.groups.includes(menu.title.toLowerCase());
        return { ...menu, activo: esActivo };
    }).filter(menu => menu.activo);
});
</script>

<style scoped>
.details-summary {
    @apply font-medium hover:cursor-pointer hover:bg-sky-700 select-none transition-all duration-200 ease-in px-3 rounded-sm py-2 text-base block;
}

.details-summary-mobile {
    @apply font-medium hover:cursor-pointer hover:bg-sky-700 select-none transition-all duration-200 ease-in rounded-sm text-base list-none;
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

aside::-webkit-scrollbar {
    width: 7px;
}

aside::-webkit-scrollbar-thumb {
    @apply bg-white rounded-full;
}
</style>