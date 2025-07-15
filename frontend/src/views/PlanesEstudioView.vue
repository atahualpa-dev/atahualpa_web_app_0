<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center">
    <div>
      <SideBarView />
    </div>

    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
      <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Registro de planes de estudio
      </h2>

      <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
        <input class="base-input w-full md:w-2/5 border-2 border-gray-400" 
          maxlength="150"
          type="text"
          placeholder="Buscar planes (ej: curso)"
          v-model="search" />
        <router-link :to="{ name: 'form-planes-estudio', query: { mode: 'create' } }">
          <button class="base-button py-2 text-sm px-3 hover:scale-100">
            + Nuevo plan
          </button>
        </router-link>
      </section>

      <section class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
        <div v-if="loading" class="text-center py-8">Cargando planes de estudio...</div>
        <div v-else-if="errorLoading" class="text-red-500 text-center py-8">Error al cargar los planes de estudio</div>
        <table v-else class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
          <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
            <tr>
              <th class="py-2 px-4">Curso</th>
              <th class="py-2 px-4">Subnivel</th>
              <th class="py-2 px-4">Periodos requeridos</th>
              <th class="py-2 px-4">Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="plan in planesEstudio" :key="plan.id"
              class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-2 md:mb-0 align-top">
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Curso">{{ plan.curso_detalle?.nombre }}</td>
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Subnivel">{{ plan.curso_detalle?.subnivel }}</td>
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Periodos">{{ plan.periodos_pedagogicos_requeridos }}</td>
              <td class="py-2 px-4 block md:table-cell">
                <div class="flex flex-wrap justify-center gap-2">
                  <router-link :to="{ name: 'form-planes-estudio', query: { mode: 'update', id: plan.id } }">
                    <button class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs">
                      <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                    </button>
                  </router-link>
                  <button @click="confirmarEliminar(plan)"
                    class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs">
                    <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </section>

      <div class="flex justify-center items-center gap-2 mt-4">
        <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 }">
          <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
        </button>
        <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
        <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || planesEstudio.length === 0"
          @click="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || planesEstudio.length === 0 }">
          <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
        </button>
      </div>
    </main>
    <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <VentanaConfirmacion :message="confirmationMessage" @response="handleConfirmationResponse" />
    </div>
    <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
      <Notificacion :message="notificationMessage" :type="notificationType" @close-notification="visibleNotification = false" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import planEstudioService from '../services/planEstudioService';

import editIcon from '../assets/icons/edit-icon.ico';
import deleteIcon from '../assets/icons/delete-icon.ico';
import backArrowIcon from '../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import Notificacion from '../components/Notificacion.vue';

const planesEstudio = ref([]);
const totalPages = ref(1);
const currentPage = ref(1);
const search = ref('');
const loading = ref(true);
const errorLoading = ref(false);
const planEliminar = ref(null);
const visibleConfirmationView = ref(false);
const confirmationMessage = ref('');
const visibleNotification = ref(false);
const notificationMessage = ref('');
const notificationType = ref('');

const loadPlanesEstudio = async (page, query = null) => {
  loading.value = true;
  const result = await planEstudioService.getPlanesEstudio(page, query);
  if (result.success) {
    planesEstudio.value = result.planes;
    totalPages.value = result.totalPages;
    currentPage.value = page;
    errorLoading.value = false;
  } else {
    errorLoading.value = true;
  }
  loading.value = false;
};

onMounted(() => {
  loadPlanesEstudio(1);
});

const confirmarEliminar = (plan) => {
  planEliminar.value = plan;
  confirmationMessage.value = '¿Seguro que deseas eliminar esta asignatura?';
  visibleConfirmationView.value = true;
};

const handleConfirmationResponse = async (response) => {
  visibleConfirmationView.value = false;
  if (!response) return;
  const result = await planEstudioService.deletePlanEstudio(planEliminar.value.id);
  handleNotification(result);
  if (result) await loadPlanesEstudio(currentPage.value);
};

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

watch(() => search.value, (newSearch) => {
  setTimeout(() => {
    loadPlanesEstudio(1, newSearch);
  }, 1500);
});

function nextPage() {
  if (currentPage.value < totalPages.value) loadPlanesEstudio(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) loadPlanesEstudio(currentPage.value - 1, search.value);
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
