<template>
    <div class="w-full h-full mx-auto p-0 m-0 justify-center">
        <div>
            <SideBarView />
        </div>
        <div v-if="visibleForm" 
            id="formulario-periodo-lectivo"
            class="absolute inset-0 z-40 bg-black bg-opacity-50 flex items-center justify-center">
            <FormularioPeriodoLectivo 
                :mode="mode" 
                :visibleForm="visibleForm"
                :periodoLectivoData="periodoLectivoData"
                @success="handleCloseForm"
                @shouldReload="loadPeriodosLectivos(currentPage)">
            </FormularioPeriodoLectivo>
        </div>
        <main id="content"
            class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
            <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Registro de periodos lectivos
            </h2>
            <section id="search-create-controls" class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">              
                <input class="base-input w-full md:w-2/5 border-2 border-gray-400" 
                maxlength="150" 
                type="text"
                placeholder="Buscar periodos (eg: año, nombre)"
                v-model="search" />
                <button class="base-button py-2 text-sm px-3 hover:scale-100" 
                    @click="abrirFormularioNuevo">
                    + Nuevo periodo
                </button>
            </section>
            <section id="tabla-periodos-lectivos"
            class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
                <div v-if="loading" class="text-center py-8">Cargando periodos lectivos...</div>
                <div v-else-if="errorLoading" class="text-red-500 text-center py-8">Error al cargar los periodos lectivos</div>
                <table v-else  class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
                    <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
                        <tr>
                            <th class="py-2 px-4">Nombre</th>
                            <th class="py-2 px-4">Fecha inicio</th>
                            <th class="py-2 px-4">Fecha Finalizacion</th>
                            <th class="py-2 px-4">Estado</th>
                            <th class="py-2 px-4">Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="periodoLectivo in periodosLectivos" 
                        :key="periodoLectivo.id"
                        class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-2 md:mb-0 align-top">
                            <td  class="py-2 px-4 block md:table-cell font-normal" data-label="Nombre">{{ periodoLectivo.nombre }}</td>
                            <td  class="py-2 px-4 block md:table-cell font-normal" data-label="Inicio">{{ periodoLectivo.inicio }}</td>
                            <td  class="py-2 px-4 block md:table-cell font-normal" data-label="Finalizacion">{{ periodoLectivo.finalizacion }}</td>
                            <td  class="py-2 px-4 block md:table-cell font-medium" 
                            data-label="Estado"
                            :class="periodoLectivo.en_curso ? 'text-green-600' : 'text-red-600'">
                                {{ periodoLectivo.en_curso ? 'En curso':'Finalizado'}}
                            </td>
                            <td class="py-2 px-4 block md:table-cell" data-label="Acciones">
                                <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                                <button @click="abrirFormularioEditar(periodoLectivo)"
                                class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs">
                                    <img :src="editIcon" class="w-7 h-7" alt="Editar">
                                </button>
                                <button @click="confirmarEliminar(periodoLectivo)"
                                class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs">
                                    <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar">
                                </button>
                                <button @click="confirmarFinalizar(periodoLectivo)"
                                v-if="periodoLectivo.en_curso"
                                class="bg-blue-500 hover:bg-blue-600 text-white px-2 py-1 rounded text-xs">
                                    Finalizar
                                </button>
                                </div>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </section>
            <div class="flex justify-center items-center gap-2 mt-4 " >
                <button class="px-3 py-1 rounded" 
                :disabled="currentPage === 1" 
                @click="prevPage"
                :class = "{ 'cursor-not-allowed' : currentPage === 1 }">
                    <img :src="backArrowIcon"
                    alt="previous page" class="w-9 h-9 hover:scale-105">
                </button>
                <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
                <button class="px-3 py-1 rounded" 
                :disabled="currentPage >= totalPages || periodosLectivos.length === 0"
                :class = "{ 'cursor-not-allowed' : currentPage >= totalPages || periodosLectivos.length === 0 }"
                @click="nextPage">
                    <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110">
                </button>
            </div>
        </main>

        <div v-if="visibleConfirmationView"  class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <VentanaConfirmacion 
            :message="confirmationMessage" 
            @response="handleConfirmationResponse">
            </VentanaConfirmacion>
        </div>
        <div v-if="visibleConfirmPassword" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
            <VerificadorContrasena
            @authenticationResult="handleConfirmPasswordResponse">
            </VerificadorContrasena>
        </div>
        <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
            <Notificacion
            :message="notificationMessage"
            :type="notificationType"
            @close-notification="visibleNotification = false">
            </Notificacion>
        </div>
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import FormularioPeriodoLectivo from '../components/periodos_lectivos/FormularioPeriodoLectivo.vue';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import VerificadorContrasena from '../components/VerificadorContrasena.vue';
import Notificacion from '../components/Notificacion.vue';
import {ref,onMounted,watch} from 'vue';
import periodoLectivoService from '../services/periodoLectivoService';
import editIcon from '../assets/icons/edit-icon.ico'
import deleteIcon from '../assets/icons/delete-icon.ico'
import backArrowIcon from '../assets/icons/back-arrow-icon.ico'
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico'

const visibleForm = ref(false);
const visibleConfirmationView = ref(false);
const visibleConfirmPassword = ref(false);
const visibleNotification = ref(false);
const confirmationMessage = ref(''); // Para enviar mensajes a la ventana de confirmación
const mode = ref('create');
const pendingAction = ref ('');
const periodosLectivos = ref([]);
const periodoLectivoEliminar = ref(null)
const totalPages  = ref(0);
const currentPage = ref(1);
const periodoLectivoData = ref ({});
const search = ref('');
const loading = ref(true);
const errorLoading = ref(false);
const notificationMessage = ref('');
const notificationType = ref('');

onMounted( () =>{
    loadPeriodosLectivos(1);
});

watch( () => search.value, 
    (newSearch) =>{
        if (!newSearch.trim()) return
        setTimeout( async () =>{
            await loadPeriodosLectivos(1, newSearch);
        }, 900);
    }
);

const loadPeriodosLectivos = async (page, search=null) =>{
    const getPeriodosLectivosResult = await periodoLectivoService.getPeriodosLectivos(page, search);
    periodosLectivos.value = getPeriodosLectivosResult.periodosLectivos;
    totalPages.value = getPeriodosLectivosResult.totalPages;
    currentPage.value = page;
    const success = getPeriodosLectivosResult.success;
    if (periodosLectivos.value.length === 0 && page > 1) {
        loadPeriodosLectivos(page - 1);
        return
    }
    if (!success && periodosLectivos.value.length === 0) {
        errorLoading.value = true
        loading.value = false
        return;
    }else{
        loading.value = false;
    }
}

const abrirFormularioNuevo = () => {
    visibleForm.value = true;
    mode.value = 'create';
}

const abrirFormularioEditar = (periodoLectivo) => {
    visibleForm.value = true;
    mode.value = 'update';
    periodoLectivoData.value = periodoLectivo;
}

const openConfirmationView = (message) => {
    visibleConfirmationView.value = true;
    confirmationMessage.value = message;
}

const openConfirmPasswordView = () => {
    visibleConfirmPassword.value = true;
}

const handleConfirmationResponse = (response) => {
    visibleConfirmationView.value = false;
    if (response === false) return;
    openConfirmPasswordView();
}

const handleConfirmPasswordResponse = async (response) =>{
    visibleConfirmPassword.value = false;
    if (response === false){
        handleNotification(false, "Error de contraseña")
        return
    }
    let result = false
    switch(pendingAction.value){
        case 'eliminar':
            result = await periodoLectivoService.deletePeriodoLectivo(periodoLectivoEliminar.value.id);
            break
        case 'finalizar':
            result = await periodoLectivoService.finishPeriodolectivo(periodoLectivoEliminar.value.id);
            break;
    }
    handleNotification(result);
    await loadPeriodosLectivos(currentPage.value);
}

const confirmarEliminar = (periodoLectivo) =>{
    pendingAction.value = 'eliminar';
    periodoLectivoEliminar.value = periodoLectivo;
    openConfirmationView(`¿Seguro que deseas eliminar el periodo lectivo?`);
}

const confirmarFinalizar = (periodoLectivo) => {
    pendingAction.value = 'finalizar';
    periodoLectivoEliminar.value = periodoLectivo;
    openConfirmationView(`¿Seguro que deseas finalizar el periodo lectivo?`);
}

function nextPage() {
    if (currentPage.value < totalPages.value) {
        loadPeriodosLectivos(currentPage.value + 1);
    }
}
function prevPage() {
    if (currentPage.value > 1) {
        loadPeriodosLectivos(currentPage.value - 1);
    }
}

const handleCloseForm = (response) =>{
    visibleForm.value = false;
    handleNotification(response);
}

const handleNotification = (result, message) =>{
    visibleNotification.value = true;
    if (result === true){
        notificationType.value = 'success';
        notificationMessage.value = message? message: 'Datos guardados con éxito';
    }else if (result === false){
        notificationType.value = 'error';
        notificationMessage.value = message? message : 'No se pudo guardar los datos';
    }else{
        visibleNotification.value = false;
    }
} 

</script>

<style scoped>
@media (max-width: 1024px) {

  table,
  tbody,
  td,
  tr {
    display: inline-block;
    margin: 5px;
  }

  td {
    padding: 8px 4px;
    margin-bottom: 5px;
  }


  th {
    display: none;
    margin: 0;
  }

  td[data-label]:before {
    content: attr(data-label);
    font-weight: 600;
    display: block;
    margin-bottom: 0.25rem;
  }
}
</style>