<template>
    <div class="w-full h-full mx-auto p-0 m-0 justify-center">
        <div>
            <SideBarView />
        </div>
        <main id="content"
            class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center z-10">
            <h2
                class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Gestión de la carga horaria docente
            </h2>
            <section class="w-full mt-6 bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
                <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Controles
                    disponibles</p>
                <div class="flex flex-wrap mt-3 md:mt-6 justify-center md:justify-start gap-x-2 gap-y-3  md:gap-4">
                    <button class="base-button py-1 px-3 bg-blue-600 text-white text-sm"
                        :disabled="!currentPeriodoLectivo" @click="newHorario">
                        Nueva carga horaria
                    </button>
                    <button class="base-button py-1 px-3 bg-emerald-600 hover:bg-emerald-700 text-white text-sm disabled:bg-gray-400 disabled:cursor-not-allowed"
                        :disabled="!currentPeriodoLectivo || !horarioData || !horarioData.success" @click="confirmarGuardar">
                        Guardar cambios
                    </button>
                    <button class="base-button py-1 px-3 bg-red-600 hover:bg-red-700 text-white text-sm disabled:bg-gray-400 disabled:cursor-not-allowed"
                        :disabled="!currentPeriodoLectivo || !existsHorario" @click="confirmarEliminar">
                        Eliminar carga horaria actual
                    </button>
                </div>
                <p class="mt-3 text-red-500 text-xs font-medium" v-if="mensaje">{{ mensaje }}</p>
            </section>

            <section class="mt-6 w-full bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
                <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400  mb-4">Distributivo docente</p>
                <p v-if="horarioData && mode === 'new'" class="text-xs text-emerald-500 font-medium">¡Un nuevo horario
                    ha sido generado!</p>
                <button v-if="horarioData && horarioData.logs"
                 class="rounded-lg text-gray-500 mt-1 hover:text-gray-700 hover:bg-gray-200 mx-auto underline text-xs font-semibold px-2 py-1"
                @click="visibleLogs = true">
                    Ver registro del proceso
                </button>
                <div v-if="horarioData && currentPeriodoLectivo" class="w-full overflow-x-auto">
                    <TablaCargaHoraria :data="horarioData" :periodo-lectivo="currentPeriodoLectivo">
                    </TablaCargaHoraria>
                </div>
            </section>
        </main>
        <div v-if="visibleLoading" id="loading"
            class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-30">
            <div class="bg-white rounded-xl p-3 flex flex-col items-center justify-center gap-2">
                <p class="font-semibold text-gray-500">{{ loadingMessage }}</p>
                <img :src="LoopIcon" alt="Cargando..." class="w-10 h-10 object-contain"
                    :class="visibleLoading ? 'animate-spin' : ''">
            </div>
        </div>
        <div v-if="visibleConfirmationView"
            class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <VentanaConfirmacion :message="confirmationMessage" @response="handleConfirmationResponse" />
        </div>

        <div v-if="horarioData && horarioData.logs && visibleLogs" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <div class="bg-gray-900 text-white rounded-xl shadow-2xl max-w-2xl w-[90%] max-h-[80vh] overflow-y-auto p-6 border border-gray-700">
                <div class="relative bg-gray-900 z-30">
                    <button @click="visibleLogs = false"
                    class="absolute -top-1 right-2 text-white text-2xl hover:text-red-400 font-bold">&times;</button>
                    <h2 class="text-xl font-bold mb-2 border-b border-gray-600 pb-2">Registro del proceso</h2>
                </div>
                <p class="text-sm mb-4 font-medium" 
                :class="horarioData.success ? 'text-emerald-400' : 'text-red-400'">Status: {{ horarioData.status }}</p>
                <div class="space-y-2 text-sm pl-2 border-l-4"
                    :class="horarioData.success ? 'border-emerald-400' : 'border-red-400'">
                    <p v-for="(log, index) in horarioData.logs" :key="index" class="whitespace-pre-wrap text-gray-200 px-2">
                        {{ log }}
                    </p>
                    <div class="bg-gray-700 rounded-lg px-2 py-1.5">
                        <p class="text-white text-sm"><span class="font-bold">Tiempo de resolución:</span> {{ horarioData.tiempo_resolucion }}</p>
                        <p class=" text-sm font-semibold"
                        :class="horarioData.success ? 'text-emerald-400' : 'text-red-400'"> {{ horarioData.resultado }}</p>
                    </div>
                    
                </div>
            </div>
        </div>
        <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
            <Notificacion :message="notificationMessage" :type="notificationType" @close-notification="visibleNotification = false" />
        </div>
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import periodoLectivoService from '../services/periodoLectivoService';
import horarioService from '../services/horariosService';
import { ref, onMounted } from 'vue';
import TablaCargaHoraria from '../components/TablaCargaHoraria.vue';
import LoopIcon from '../assets/icons/loop-icon.png';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import Notificacion from '../components/Notificacion.vue';

const currentPeriodoLectivo = ref(null);
const mensaje = ref('');
const mode = ref('new'); //new o save o delete
const horarioData = ref(null);
const visibleLoading = ref(false);
const loadingMessage = ref('');
const visibleConfirmationView = ref(false);
const confirmationMessage = ref('');
const visibleLogs = ref(false)
const visibleNotification = ref(false);
const notificationMessage = ref('');
const notificationType = ref('');
const existsHorario = ref(false);

onMounted(async () => {
    currentPeriodoLectivo.value = await periodoLectivoService.getCurrentPeriodoLectivo();
    if (!currentPeriodoLectivo.value) {
        mensaje.value = 'No hay un periodo lectivo activo';
    }
    existsHorario.value = await horarioService.existsHorarioDistributivo();
    if (existsHorario.value) {
        mode.value = 'save';
        visibleLoading.value = true;
        loadingMessage.value = 'Cargando horario actual...';
        horarioData.value = await horarioService.getHorarioActual()
        visibleLoading.value = false;
    }
})

const newHorario = async () => {
    visibleLoading.value = true;
    loadingMessage.value = 'Generando nueva carga horaria...';
    horarioData.value = await horarioService.generateNewHorario();
    if (horarioData.value) {
        mode.value = 'new';
        console.log(horarioData.value);
        if(horarioData.value && horarioData.value.success && 
            (horarioData.value.horarios_por_grado && Object.keys(horarioData.value.horarios_por_grado).length === 0) 
            || (horarioData.value.periodos_docentes_por_grado && Object.keys(horarioData.value.periodos_docentes_por_grado).length === 0) ) {
            horarioData.value.success = false;
            horarioData.value.resultado = 'No se pudo generar la carga horaria';
            horarioData.value.status = 'NO VALUES PROVIDED';
        }
    }
    visibleLoading.value = false;
    visibleLogs.value = true;
}

const confirmarGuardar = () => {
    mode.value = 'save';
    confirmationMessage.value = '¿Desea guardar el horario actual?';
    visibleConfirmationView.value = true;
}

const confirmarEliminar = () => {
    mode.value = 'delete';
    confirmationMessage.value = '¿Desea eliminar el horario actual?';
    visibleConfirmationView.value = true;
}

const handleConfirmationResponse = async (response) => {
    visibleConfirmationView.value = false;
    if (!response) return;
    switch (mode.value) {
        case "save":
            const horarios_por_grado = horarioData.value.horarios_por_grado;
            const periodos_docentes_por_grado = horarioData.value.periodos_docentes_por_grado;
            visibleLoading.value = true;
            loadingMessage.value = 'Guardando horario...';
            const resultSave = await horarioService.saveHorario(horarios_por_grado, periodos_docentes_por_grado);
            visibleLoading.value = false;
            mode.value = 'save';
            if (resultSave && resultSave.success) {
                existsHorario.value = true;
                handleNotification(true, 'Horario guardado correctamente');
            }else{
                handleNotification(false, 'Error al guardar el horario');
            }
            break;
        case "delete":
            visibleLoading.value = true;
            loadingMessage.value = 'Eliminando horario...';
            const resultDelete = await horarioService.deleteHorario(currentPeriodoLectivo.value.id);
            if (resultDelete) {
                mode.value = 'new';
                horarioData.value = null;
                existsHorario.value = false;
                handleNotification(true, 'Horario eliminado correctamente');
            }else{
                handleNotification(false, 'Error al eliminar el horario');
            }
            visibleLoading.value = false;
            break;
    }
}

function handleNotification(result, message) {
  visibleNotification.value = true;
  if (result) {
    notificationType.value = 'success';
    notificationMessage.value = message || 'Datos guardados correctamente';
  } else if(result === false) {
    notificationType.value = 'error';
    notificationMessage.value = message || 'Error al guardar los datos';
  }else{
    visibleNotification.value = false;
  }
}

</script>

<style scoped></style>