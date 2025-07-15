<template>
  <div class="w-full  mx-auto p-0 m-0 justify-center">
    <div v-if="visibleForm"  class="md:fixed z-50">
        <SideBarView></SideBarView>
    </div>
    <div v-if="visibleForm" class="md:fixed z-50 inset-0 bg-gray-200 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center gap-4 md:gap-8">
      <FormularioGrado
        :mode="mode"
        :gradoData="gradoData"
        :visibleForm="visibleForm"
        @success="handleCloseForm"
        @shouldReload="loadGrados(currentPage)"
      />
    </div>

    <!-- Contenido principal -->
    <section id="grado-content" >
      <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Registro de paralelos (grados)
      </h2>

      <!-- Barra de búsqueda + botón crear -->
      <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
        <input class="base-input w-full md:w-2/5 border-2 border-gray-400"
          maxlength="150"
          type="text"
          placeholder="Buscar paralelos"
          v-model="search" />
        <button class="base-button py-2 text-sm px-3 hover:scale-100" @click="abrirFormularioNuevo">
          + Nuevo paralelo
        </button>
      </section>

      <!-- Tabla de resultados -->
      <section class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
        <div v-if="loading" class="text-center py-8">Cargando grados...</div>
        <div v-else-if="errorLoading" class="text-red-500 text-center py-8">Error al cargar los grados</div>
        <table v-else class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
          <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
            <tr>
              <th class="py-2 px-4">Paralelo</th>
              <th class="py-2 px-4">Curso</th>
              <th class="py-2 px-4">Periodo</th>
              <th class="py-2 px-4">Jornada</th>
              <th class="py-2 px-4">N° Estudiantes</th>
              <th class="py-2 px-4">Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="grado in grados" :key="grado.id"
              class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-2 md:mb-0 align-top">
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Paralelo">{{ grado.paralelo }}</td>
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Curso">{{ grado.curso_detalle?.nombre }}</td>
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Periodo">{{ grado.periodo_lectivo_detalle?.nombre }}</td>
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Jornada">{{ grado.jornada_detalle?.nombre }}</td>
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="N° Estudiantes">{{ grado.nro_estudiantes }}</td>
              <td class="py-2 px-4 block md:table-cell">
                <div class="flex flex-wrap justify-center gap-2">
                  <button @click="abrirFormularioEditar(grado)"
                    class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs">
                    <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                  </button>
                  <button @click="confirmarEliminar(grado)"
                    class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs">
                    <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </section>

      <!-- Paginación -->
      <div class="flex justify-center items-center gap-2 mt-4">
        <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 }">
          <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
        </button>
        <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
        <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || grados.length === 0"
          @click="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || grados.length === 0 }">
          <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
        </button>
      </div>
    </section>

    <!-- Confirmación -->
    <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <VentanaConfirmacion :message="confirmationMessage" @response="handleConfirmationResponse" />
    </div>

    <!-- Notificación -->
    <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
      <Notificacion :message="notificationMessage" :type="notificationType" @close-notification="visibleNotification = false" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import FormularioGrado from '../components/grados/FormularioGrado.vue';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import Notificacion from '../components/Notificacion.vue';
import gradoService from '../services/gradoService.js';

import editIcon from '../assets/icons/edit-icon.ico';
import deleteIcon from '../assets/icons/delete-icon.ico';
import backArrowIcon from '../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico';

const grados = ref([]);
const visibleForm = ref(false);
const visibleConfirmationView = ref(false);
const visibleNotification = ref(false);
const gradoData = ref({});
const mode = ref('create');
const gradoEliminar = ref(null);
const search = ref('');
const loading = ref(true);
const errorLoading = ref(false);
const currentPage = ref(1);
const totalPages = ref(1);
const confirmationMessage = ref('');
const notificationMessage = ref('');
const notificationType = ref('');

onMounted(() => {
  loadGrados(1);
});

watch(() => search.value, (val) => {
  setTimeout(() => {
    loadGrados(1, val);
  }, 900);
});

const loadGrados = async (page, query = null) => {
  loading.value = true;
  const result = await gradoService.getGrados(page, query);
  if (result.success) {
    grados.value = result.grados;
    totalPages.value = result.totalPages;
    currentPage.value = page;
    errorLoading.value = false;
  } else {
    errorLoading.value = true;
  }
  loading.value = false;
};

const abrirFormularioNuevo = () => {
  visibleForm.value = true;
  mode.value = 'create';
  gradoData.value = {};
};

const abrirFormularioEditar = (grado) => {
  visibleForm.value = true;
  mode.value = 'update';
  gradoData.value = grado;
};

const confirmarEliminar = (grado) => {
  gradoEliminar.value = grado;
  confirmationMessage.value = '¿Seguro que deseas eliminar este paralelo?';
  visibleConfirmationView.value = true;
};

const handleConfirmationResponse = async (response) => {
  visibleConfirmationView.value = false;
  if (!response) return;
  const result = await gradoService.deleteGrado(gradoEliminar.value.id);
  handleNotification(result);
  if (result) await loadGrados(currentPage.value);
};

const handleCloseForm = async (success) => {
  visibleForm.value = false;
  handleNotification(success);
  if (success) await loadGrados(currentPage.value);
};

function handleNotification(result, message) {
  visibleNotification.value = true;
  if (result) {
    notificationType.value = 'success';
    notificationMessage.value = message || 'Operación realizada correctamente';
  } else if (result === false) {
    notificationType.value = 'error';
    notificationMessage.value = message || 'Error en la operación';
  } else {
    visibleNotification.value = false;
  }
}

function nextPage() {
  if (currentPage.value < totalPages.value) loadGrados(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) loadGrados(currentPage.value - 1, search.value);
}
</script>

<style scoped>
@media (max-width: 1024px) {
  table, tbody, td, tr {
    display: block;
  }
  td {
    padding: 8px 4px;
  }
  td[data-label]::before {
    content: attr(data-label);
    font-weight: bold;
    display: block;
    margin-bottom: 0.25rem;
  }
  th {
    display: none;
  }
}
</style>
