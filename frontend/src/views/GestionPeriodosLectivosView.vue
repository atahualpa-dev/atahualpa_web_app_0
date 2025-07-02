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
                @closeForm="visibleForm = false"
                >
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
                placeholder="Buscar periodos (eg: año, nombre)" />
                <button class="base-button py-2 text-sm px-3 hover:scale-100" 
                    @click="abrirFormularioNuevo">
                    + Nuevo periodo
                </button>
            </section>
            <section id="tabla-periodos-lectivos"
            class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
                <table class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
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
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import FormularioPeriodoLectivo from '../components/formularios/FormularioPeriodoLectivo.vue';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import VerificadorContrasena from '../components/VerificadorContrasena.vue';
import {ref,onMounted} from 'vue';
import periodoLectivoService from '../services/periodoLectivoService';
import editIcon from '../assets/icons/edit-icon.ico'
import deleteIcon from '../assets/icons/delete-icon.ico'
import backArrowIcon from '../assets/icons/back-arrow-icon.ico'
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico'

const visibleForm = ref(false);
const visibleConfirmationView = ref(false);
const visibleConfirmPassword = ref(false);
const confirmationMessage = ref('');
const mode = ref('create');
const pendingAction = ref ('');
const periodosLectivos = ref([]);
const periodoLectivoEliminar = ref(null)
const totalPages  = ref(0);
const pageSize = ref(20);
const currentPage = ref(1);
const periodoLectivoData = ref ({});

onMounted(async () =>{
    const getPeriodosoLectivosResult = await periodoLectivoService.getPeriodosLectivos()
    periodosLectivos.value = getPeriodosoLectivosResult.periodosLectivos;
    totalPages.value = getPeriodosoLectivosResult.totalPages;
    pageSize.value = getPeriodosoLectivosResult.pageSize;
});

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
    let result = false
    if (response === false) return;
    switch(pendingAction.value){
        case 'eliminar':
            result = await periodoLectivoService.deletePeriodoLectivo(periodoLectivoEliminar.value.id);
            break
        case 'finalizar':
            result = await periodoLectivoService.finishPeriodolectivo(periodoLectivoEliminar.value.id);
            break;
    }
    console.log(result);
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