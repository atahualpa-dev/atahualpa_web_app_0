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

      <section class=" w-full px-3 relative z-[1]">
        <div v-if="loading" class="text-center py-8">Cargando planes de estudio...</div>
        <div v-else-if="errorLoading" class="text-red-500 text-center py-8">Error al cargar los planes de estudio</div>
        <!-- Mensaje visual si no hay datos registrados -->
        <div v-else-if="planesEstudio.length === 0" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center mx-auto">
          <div class="flex justify-center mb-4">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
          </div>
          <h3 class="text-xl font-semibold text-gray-800 mb-2">No existen datos registrados</h3>
          <p class="text-gray-600 mb-4">No hay planes de estudio para mostrar en este momento.</p>
        </div>
        <div v-else>
          <div class="block sm:hidden">
            <div class="relative overflow-x-auto shadow-md sm:rounded-lg">
              <div class="block w-full py-2 align-middle">
                <div class="overflow-y-auto max-h-[80vh]">
                  <table class="w-full divide-y divide-gray-200 border border-gray-300">
                    <thead class="bg-gray-100 text-sm">
                      <tr>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Curso</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Subnivel</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Periodos requeridos</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                      </tr>
                    </thead>
                    <tbody class="bg-white divide-y divide-gray-200">
                      <tr v-for="plan in planesEstudio" :key="plan.id" :class="{'bg-gray-100': plan.id % 2 === 0}">
                        <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">{{ plan.curso_detalle?.nombre }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ plan.curso_detalle?.subnivel }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ plan.periodos_pedagogicos_requeridos }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                          <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                            <router-link :to="{ name: 'form-planes-estudio', query: { mode: 'update', id: plan.id } }">
                              <button class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                                title="Editar" aria-label="Editar plan de estudio">
                                <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                              </button>
                            </router-link>
                            <button
                              @click="confirmarEliminar(plan)"
                              class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                              title="Eliminar" aria-label="Eliminar plan de estudio"
                              :disabled="loading"
                            >
                              <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                            </button>
                          </div>
                        </td>
                      </tr>
                    </tbody>
                  </table>
                </div>
              </div>
            </div>
          </div>
          <div class="hidden sm:block">
            <div class="w-full mx-auto py-6 px-3">
              <table class="w-full bg-white shadow-xl rounded-lg overflow-hidden">
                <thead class="bg-gray-100 text-sm">
                  <tr>
                    <th class="py-2 px-4">Curso</th>
                    <th class="py-2 px-4 text-center">Subnivel</th>
                    <th class="py-2 px-4 text-center">Periodos requeridos</th>
                    <th class="py-2 px-4 text-center">Acciones</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="plan in planesEstudio" :key="plan.id" class="text-xs text-gray-800 border-b border-gray-300">
                    <td class="py-2 px-4">{{ plan.curso_detalle?.nombre }}</td>
                    <td class="py-2 px-4 text-center">{{ plan.curso_detalle?.subnivel }}</td>
                    <td class="py-2 px-4 text-center">{{ plan.periodos_pedagogicos_requeridos }}</td>
                    <td class="py-2 px-4 text-center">
                      <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                        <router-link :to="{ name: 'form-planes-estudio', query: { mode: 'update', id: plan.id } }">
                          <button class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                            title="Editar" aria-label="Editar plan de estudio">
                            <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                          </button>
                        </router-link>
                        <button @click="confirmarEliminar(plan)"
                          class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                          title="Eliminar" aria-label="Eliminar plan de estudio">
                          <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                        </button>
                      </div>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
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
      <VentanaConfirmacion
        :message="confirmationMessage"
        confirmText="Eliminar"
        cancelText="Cancelar"
        @response="handleConfirmationResponse"
      />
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

let debouncerTimer = null;
watch(() => search.value, (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await loadPlanesEstudio(1, newSearch);
  }, 900);
});

function nextPage() {
  if (currentPage.value < totalPages.value) loadPlanesEstudio(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) loadPlanesEstudio(currentPage.value - 1, search.value);
}
</script>

<style scoped>
table {
  font-size: 0.75rem;
  min-width: max-content;
  margin-left: auto;
  margin-right: auto;
}

@media (max-width: 640px) {
  .overflow-x-auto {
    -webkit-overflow-scrolling: touch; 
    overflow-x: auto;
    display: block;
    width: 100vw;
    margin-left: -1rem;
    margin-right: -1rem;
  }
  
  table {
    white-space: nowrap;
  }
  
  th, td {
    min-width: 80px;
  }
}

.border {
  border: 1px solid #e2e8f0;
}

tr:not(:first-child):hover {
  background-color: #f8fafc;
}

@media (max-width: 640px) {
  thead {
    position: sticky;
    top: 0;
    z-index: 10;
  }
}
</style>
