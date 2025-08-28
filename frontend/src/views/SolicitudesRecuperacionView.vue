<template>
    <div class="w-full h-full mx-auto p-0 m-0 justify-center">
        <div>
            <SideBarView />
        </div>
        <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto">
            <h2
                class="base-h2 text-lg md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Solicitudes de recuperación de cuenta</h2>
            <section id="listado-solicitudes" class="mt-3 md:mt-6 min-w-full px-1 md:px-3">
                <details v-for="(solicitud, index) in solicitudes" :key="solicitud.id" class="bg-blanco border-gray-300 rounded-xl p-2 mt-3 shadow-md 
                group hover:shadow-lg transition-all duration-200 ">
                    <summary
                        class="px-1 list-none flex flex-wrap gap-2 justify-between items-center hover:cursor-pointer">
                        <div class="text-sm text-gray-700">
                            <span class="flex items-center gap-2 font-bold">
                                <!-- Ícono de correo -->
                                <svg xmlns="http://www.w3.org/2000/svg" 
                                    fill="none" 
                                    viewBox="0 0 24 24" 
                                    stroke="currentColor" 
                                    class="w-6 h-6 text-amber-500">
                                    <path stroke-linecap="round" 
                                        stroke-linejoin="round" 
                                        stroke-width="2" 
                                        d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8m-18 8h18a2 2 0 002-2V6a2 2 0 00-2-2H3a2 2 0 00-2 2v8a2 2 0 002 2z" />
                                </svg>
                                Correo:
                            </span>
                                {{ solicitud.user_detalle.email }}
                            <span class="text-sm" :class="solicitud.aprobado ? 'text-green-600' : 'text-red-600'"
                                v-if="solicitud.admin_detalle">
                                {{ solicitud.aprobado ? '(Aprobado)' : '(Rechazado)' }}
                            </span>
                        </div>
                        <div class="flex flex-wrap gap-2 md:gap-4">
                            <button @click="openConfirmarEliminar(solicitud)"
                                class=" bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400">
                                <img :src="DeleteIcon" class="w-7 h-7" alt="Eliminar" />
                            </button>
                            <img :src="DropdownIcon" alt="ver detalles"
                                class="w-8 h-8 object-contain transition-all duration-300 group-open:rotate-180 hover:scale-110">
                        </div>

                    </summary>
                    <div
                        class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2 p-2 text-gray-500 justify-center  mt-2 mx-1 md:mx-3">
                        <div class="flex flex-col gap-2 items-start justify-start text-sm ">
                            <span
                                class="font-bold text-gray-700 border-b-2 border-b-sky-700 px-1 font-gray-800">Información
                                general</span>
                            <p>
                                <span class="font-medium text-gray-700">Fecha de creación: </span> <br>
                                {{ formatDate( solicitud.fecha_solicitud ) }}
                            </p>
                            <p>
                                <span class="font-medium text-gray-700">Fecha de revisión: </span> <br>
                                {{ solicitud.fecha_aprobacion ? formatDate( solicitud.fecha_aprobacion ) : 'No registrado' }}
                            </p>
                        </div>
                        <div class="flex flex-col gap-2 items-start justify-start text-sm ">
                            <span
                                class="font-bold text-gray-700 border-b-2 border-b-sky-700 px-1 font-gray-800">Información
                                del usuario</span>
                            <p>
                                <span class="font-medium text-gray-700">Username: </span>
                                {{ solicitud.user_detalle.username }}
                                <span class="text-red-500 font-medium text-xs"
                                    v-if="!solicitud.user_detalle.is_active || solicitud.user_detalle.borrado">
                                    (Usuario Inactivo/Borrado)</span>
                            </p>
                            <p>
                                <span class="font-medium text-gray-700">Nombre: </span>
                                {{ solicitud.user_detalle.first_name }}
                            </p>
                            <p>
                                <span class="font-medium text-gray-700">Apellidos: </span>
                                {{ solicitud.user_detalle.last_name }}
                            </p>
                            <p>
                                <span class="font-medium text-gray-700">Correo: </span>
                                {{ solicitud.user_detalle.email }}
                            </p>
                        </div>
                        <div class="flex flex-col gap-2 items-start justify-start text-sm "
                            v-if="solicitud.admin_detalle">
                            <span
                                class="font-bold text-gray-700 border-b-2 border-b-sky-700 px-1 font-gray-800">Información
                                del administrador</span>
                            <p>
                                <span class="font-medium text-gray-700">Username: </span>
                                {{ solicitud.admin_detalle.username }}
                            </p>
                            <p>
                                <span class="font-medium text-gray-700">Nombre: </span>
                                {{ solicitud.admin_detalle.first_name }}
                            </p>
                            <p>
                                <span class="font-medium text-gray-700">Apellidos: </span>
                                {{ solicitud.admin_detalle.last_name }}
                            </p>
                            <p>
                                <span class="font-medium text-gray-700">Correo: </span>
                                {{ solicitud.admin_detalle.email }}
                            </p>
                        </div>
                    </div>
                    <div class="flex flex-wrap gap-3 justify-start p-2 mx-2" v-if="!solicitud.admin_detalle">
                        <button
                            class="bg-emerald-600 hover:bg-emerald-700 hover:scale-105 text-xs text-white px-3 py-1 rounded"
                            @click="openConfirmationView(solicitud, true)">Aprobar</button>
                        <button class="bg-red-600 hover:bg-red-700 hover:scale-105 text-xs text-white px-3 py-1 rounded"
                            @click="openConfirmationView(solicitud, false)">Rechazar</button>
                    </div>
                </details>
            </section>

            <div class="flex justify-center items-center gap-2 mt-4">
                <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
                    :class="{ 'cursor-not-allowed': currentPage === 1 }">
                    <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
                </button>
                <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
                <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || solicitudes.length === 0"
                    @click="nextPage"
                    :class="{ 'cursor-not-allowed': currentPage >= totalPages || solicitudes.length === 0 }">
                    <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
                </button>
            </div>
        </main>
        <div v-if="visibleConfirmationView"
            class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <VentanaConfirmacion :message="confirmationMessage" @response="handleConfirmationResponse" />
        </div>
        <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
            <Notificacion :message="notificationMessage" :type="notificationType"
                @close-notification="visibleNotification = false" />
        </div>
    </div>
</template>
<script setup>
import SideBarView from '../components/SideBarView.vue';
import { ref, onMounted } from 'vue';
import solicitudRecuperacionCuentaService from '../services/solicitudRecuperacionCuentaService';
import backArrowIcon from '../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico';
import DropdownIcon from '../assets/icons/dropdown-icon.ico';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import Notificacion from '../components/Notificacion.vue';
import DeleteIcon from '../assets/icons/delete-icon.ico'

const solicitudes = ref([]);
const totalPages = ref(0);
const currentPage = ref(1);
const aprobado = ref(false);
const visibleConfirmationView = ref(false);
const selectedSolicitud = ref(null)
const confirmationMessage = ref('');
const visibleNotification = ref(false);
const notificationMessage = ref('');
const notificationType = ref('');
const mode = ref('aprobacion');

onMounted(async () => {
    await loadSolicitudes(1);
    console.log(solicitudes.value);
});

const loadSolicitudes = async (page) => {
    const results = await solicitudRecuperacionCuentaService.getSolicitudes();
    solicitudes.value = results.solicitudes;
    console.log(solicitudes.value);
    totalPages.value = results.totalPages;
    currentPage.value = page;
}

function nextPage() {
    if (currentPage.value < totalPages.value) loadSolicitudes(currentPage.value + 1);
}

function prevPage() {
    if (currentPage.value > 1) loadSolicitudes(currentPage.value - 1);
}

const openConfirmationView = (solicitud, estadoAprobacion) => {
    mode.value = 'aprobacion';
    selectedSolicitud.value = solicitud;
    aprobado.value = estadoAprobacion;
    confirmationMessage.value = aprobado.value ? '¿Aprobar solicitud de recuperación de cuenta?' : '¿Rechazar solicitud de recuperación de cuenta?';
    visibleConfirmationView.value = true;
}

const openConfirmarEliminar = (solicitud) => {
    mode.value = 'eliminar';
    selectedSolicitud.value = solicitud;
    confirmationMessage.value = '¿Eliminar solicitud de recuperación de cuenta?';
    visibleConfirmationView.value = true;
}

async function handleConfirmationResponse(response) {
    visibleConfirmationView.value = false;
    if (!response) {
        aprobado.value = false;
        selectedSolicitud.value = null;
        return;
    };
    if (selectedSolicitud.value) {
        switch (mode.value) {
            case "aprobacion":
                const result = await solicitudRecuperacionCuentaService.handleSolicitud({
                    solicitud_id: selectedSolicitud.value.id,
                    aprobado: aprobado.value
                })
                handleNotification(!result.error && (result.estadoSolicitud || !result.estadoSolicitud));
                selectedSolicitud.value = null;
                aprobado.value = false;
                if (!result.error) await loadSolicitudes(currentPage.value);
                break;
            case "eliminar":
                const resultEliminar = await solicitudRecuperacionCuentaService.deleteSolicitud(selectedSolicitud.value.id);
                handleNotification(resultEliminar);
                selectedSolicitud.value = null;
                if (resultEliminar) await loadSolicitudes(currentPage.value);
                break;
        }
    }
}

function handleNotification(result, message) {
    visibleNotification.value = true;
    if (result) {
        notificationType.value = 'success';
        notificationMessage.value = message || 'Cambios aplicados correctamente';
    } else if (result === false) {
        notificationType.value = 'error';
        notificationMessage.value = message || 'Error al aplicar cambios';
    } else {
        visibleNotification.value = false;
    }
}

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


</script>