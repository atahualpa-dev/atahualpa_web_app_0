<template>
    <div class="w-full h-full mx-auto p-0 justify-center">
        <div>
            <SideBarView/>
        </div>
        <main id="content" class="fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto z-10 flex flex-col items-center">
            <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Notificaciones
            </h2>

            <div v-if="!periodoLectivoActivo" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center">
                <div class="flex justify-center mb-4">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                    </svg>
                </div>
                <h3 class="text-xl font-semibold text-gray-800 mb-2">Período Académico Inactivo</h3>
                <p class="text-gray-600 mb-4">No es posible enviar mensajes hasta que se exista un período académico activo.</p>
            </div>

            <div v-if="periodoLectivoActivo" class="bg-white w-full mt-4 md:mt-7 max-w-4xl rounded-xl shadow-md border border-gray-200 flex flex-wrap justify-between py-2 px-4 md:sticky top-0">
                <button class="flex items-center gap-2 border-2 border-gray rounded-md px-3 py-1.5 text-sm font-medium text-gray-700 border-b-4
                hover:bg-gray-50 hover:border-amber-400 transition-all duration-200 ease"
                @click="visibleForm = true">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                    </svg>
                    Nuevo
                </button>
                <ul class="flex gap-3 flex-wrap mt-2 md:mt-0">
                <li>
                        <button class="flex items-center gap-2 border-2 border-gray rounded-md px-3 py-1.5 text-sm font-medium text-gray-700 border-b-4
                        hover:bg-gray-50 hover:border-amber-400 transition-all duration-200 ease"
                        @click="setRecibidos"
                        :class="{'bg-gray-50 border-amber-400': extraFilters.recibidos}">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4" />
                            </svg>
                            Recibidos
                        </button>
                    </li>
                    <li>
                        <button class="flex items-center gap-2 border-2 border-gray rounded-md px-3 py-1.5 text-sm font-medium text-gray-700 border-b-4
                        hover:bg-gray-50 hover:border-amber-400 transition-all duration-200 ease"
                        @click="setEnviados"
                        :class="{'bg-gray-50 border-amber-400': extraFilters.enviados}">
                            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                            </svg>
                            Enviados
                        </button>
                    </li>
                    
                </ul>
            </div>

            <!-- Lista de Notificaciones -->
            <div v-if="periodoLectivoActivo" class="w-full mt-6 max-w-5xl mx-auto px-5">
                <!-- Lista de notificaciones -->
                <div class="space-y-4">
                    <div v-for="notificacion in notificaciones" :key="notificacion.id" 
                         class="bg-white rounded-xl shadow-md border border-gray-200 p-4 hover:shadow-lg transition-shadow">
                        <!-- Header -->
                        <div class="flex justify-between flex-wrap items-start mb-3">
                            <div>
                                <h3 class="text-base font-semibold text-gray-800">{{ notificacion.asunto }}</h3>
                                <p class="text-xs text-gray-500">
                                    {{ formatDate(notificacion.fecha_envio) }}
                                </p>
                            </div>
                            <span class="px-2 py-1 text-xs font-semibold rounded-full" 
                                    :class="notificacion.tipo === 'INTERNO' ? 'bg-blue-100 text-blue-800' : 'bg-green-100 text-green-800'">
                                {{ notificacion.tipo }}
                            </span>
                        </div>

                        <!-- Remitente -->
                        <div class="mb-1">
                            <p class="text-sm text-gray-600">
                                <span class="font-medium">De:</span> 
                                {{ notificacion.remitente_detalle?.username || 'Sistema' }}
                            </p>
                        </div>

                        <div class="mb-2">
                            <p class="text-sm text-gray-600 font-medium mb-1">
                                Para: 
                            </p>
                            <div class="flex flex-wrap gap-2">
                                <span v-if="notificacion.detalle_destinatarios_internos" v-for="destinatario in notificacion.detalle_destinatarios_internos" :key="destinatario.id"
                                      class="inline-flex items-center px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded-full">
                                    {{ destinatario.username }}
                                </span>
                                <span v-if="notificacion.detalle_destinatarios_externos" v-for="(destinatario, index) in notificacion.detalle_destinatarios_externos" :key="index"
                                      class="inline-flex items-center px-2 py-1 bg-green-100 text-green-800 text-xs rounded-full">
                                    {{ destinatario.correo }}
                                </span>
                            </div>
                        </div>

                        <div class="flex flex-wrap justify-between items-center mt-3">
                            <button class="flex items-center gap-2 border-2 border-gray rounded-md px-3 py-1.5 text-xs font-semibold text-gray-700 border-b-4
                hover:bg-gray-50 hover:border-amber-400 transition-all duration-200 ease"
                            @click="openNotificacionDetails(notificacion)">
                                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                        d="M2.458 12C3.732 7.943 7.523 5 12 5c4.477 0 8.268 2.943 9.542 7-1.274 4.057-5.065 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/>
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                                        d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
                                </svg>
                                Ver detalles
                            </button>
                        </div>
                    </div>
                </div>

                <div v-if="notificaciones.length > 0" class="flex flex-wrap justify-center items-center gap-2 mt-6">
                    <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
                            :class="{ 'cursor-not-allowed opacity-50': currentPage === 1 }">
                        <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
                    </button>
                    <span class="font-medium text-gray-700">Página {{ currentPage }} de {{ totalPages }}</span>
                    <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || notificaciones.length === 0"
                            @click="nextPage"
                            :class="{ 'cursor-not-allowed opacity-50': currentPage >= totalPages || notificaciones.length === 0 }">
                        <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
                    </button>
                </div>
            </div>
        </main>
    </div>

    <div class="fixed inset-0 z-20 flex items-center justify-center bg-gray-900 bg-opacity-50" v-if="visibleForm">
        <FormularioNotificaciones @close="closeForm" :notificacionData="notificacionData" />
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import FormularioNotificaciones from '../components/FormularioNotificaciones.vue';
import { ref, onMounted } from 'vue';
import backArrowIcon from '../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico';
import notificacionesService from '../services/notificacionesService';
import periodoLectivoService from '../services/periodoLectivoService';

const visibleForm = ref(false);
const notificaciones = ref([]);
const totalPages = ref(1);
const currentPage = ref(1);
const loading = ref(false);
const errorLoading = ref(false);
const periodoLectivoActivo = ref(true);

const extraFilters = ref({
    recibidos: true,
    enviados: false,
});

const notificacionData = ref({});
const closeForm = () => {
    visibleForm.value = false;
    notificacionData.value = {};
    loadNotificaciones(1);
};

const setRecibidos = () => {
    extraFilters.value.recibidos = true;
    extraFilters.value.enviados = false;
    loadNotificaciones(1);
};

const setEnviados = () => {
    extraFilters.value.recibidos = false;
    extraFilters.value.enviados = true;
    loadNotificaciones(1);
};

const formatDate = (dateString) => {
    const date = new Date(dateString);
    return new Intl.DateTimeFormat('es-ES', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    }).format(date);
};

const loadNotificaciones = async (pageNum, query = null) => {
    loading.value = true;
    errorLoading.value = false;
    
    try {
        const result = await notificacionesService.getNotificaciones(pageNum, query, extraFilters.value);
        
        if (result.success) {
            notificaciones.value = result.notificaciones;
            totalPages.value = result.totalPages;
            currentPage.value = pageNum;
        } else {
            errorLoading.value = true;
        }
    } catch (error) {
        console.error('Error loading notifications:', error);
        errorLoading.value = true;
    } finally {
        loading.value = false;
    }
};

const nextPage = () => {
    if (currentPage.value < totalPages.value) {
        loadNotificaciones(currentPage.value + 1);
    }
};

const prevPage = () => {
    if (currentPage.value > 1) {
        loadNotificaciones(currentPage.value - 1);
    }
};

const openNotificacionDetails = (notificacion) => {
    notificacionData.value = notificacion;
    visibleForm.value = true;
};

onMounted(async () => {
    await loadNotificaciones(1);
    const periodoLectivo = await periodoLectivoService.getCurrentPeriodoLectivo();
    periodoLectivoActivo.value = periodoLectivo !== null;
});
</script>

<style scoped>

svg {
    transition: all 0.2s ease;
}

button:hover svg {
    transform: scale(1.1);
    stroke: #f59e0b;
}

.animate-spin {
    animation: spin 1s linear infinite;
}

@keyframes spin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}
</style>