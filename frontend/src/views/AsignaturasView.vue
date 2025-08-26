<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center">
    <div>
      <SideBarView />
    </div>

    <div v-if="visibleForm" class="absolute inset-0 z-40 bg-black bg-opacity-50 flex items-center justify-center">
      <FormularioAsignatura 
        :mode="mode"
        :visibleForm="visibleForm"
        :asignaturaData="asignaturaData"
        @success="handleCloseForm"
        @shouldReload="loadAsignaturas(currentPage)" />
    </div>

    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
      <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Registro de asignaturas
      </h2>

      <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
        <input class="base-input w-full md:w-2/5 border-2 border-gray-400" 
          maxlength="150"
          type="text"
          placeholder="Buscar asignaturas"
          v-model="search" />
        <button class="base-button py-2 text-sm px-3 hover:scale-100" @click="abrirFormularioNuevo">
          + Nueva asignatura
        </button>
      </section>

      <section class="w-full px-3 relative z-[1]">
        <div v-if="loading" class="text-center py-8">Cargando asignaturas...</div>
        <div v-else-if="errorLoading" class="text-red-500 text-center py-8">Error al cargar las asignaturas</div>
        <!-- Mensaje visual si no hay datos registrados -->
        <div v-else-if="asignaturas.length === 0" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center mx-auto">
          <div class="flex justify-center mb-4">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
          </div>
          <h3 class="text-xl font-semibold text-gray-800 mb-2">No existen datos registrados</h3>
          <p class="text-gray-600 mb-4">No hay asignaturas para mostrar en este momento.</p>
        </div>
        <!-- Tabla con scroll SOLO en móviles -->
        <div v-else>
          <div class="block sm:hidden">
            <div class="relative overflow-x-auto shadow-md sm:rounded-lg">
              <div class="block w-full py-2 align-middle">
                <div class="overflow-y-auto max-h-[80vh]">
                  <table class="w-full divide-y divide-gray-200 border border-gray-300">
                    <thead class="bg-gray-100 text-sm">
                      <tr>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Nombre</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Optativa</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Técnica</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                      </tr>
                    </thead>
                    <tbody class="bg-white divide-y divide-gray-200">
                      <tr v-for="asignatura in asignaturas" :key="asignatura.id" :class="{'bg-gray-100': asignatura.id % 2 === 0}">
                        <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">{{ asignatura.nombre }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ asignatura.es_optativa ? 'Sí' : 'No' }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ asignatura.es_tecnica ? 'Sí' : 'No' }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                          <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                            <button @click="abrirFormularioEditar(asignatura)"
                              class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                              title="Editar" aria-label="Editar asignatura">
                              <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                            </button>
                            <button @click="confirmarEliminar(asignatura)"
                              class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                              title="Eliminar" aria-label="Eliminar asignatura">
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
          <!-- Tabla normal en escritorio -->
          <div class="hidden py-6 px-3 sm:block">
            <table class="w-full bg-white shadow-xl rounded-lg overflow-hidden">
              <thead class="bg-gray-100 text-sm">
                <tr>
                  <th class="py-2 px-4">Nombre</th>
                  <th class="py-2 px-4 text-center">Optativa</th>
                  <th class="py-2 px-4 text-center">Técnica</th>
                  <th class="py-2 px-4 text-center">Especialidad</th>
                  <th class="py-2 px-4 text-center">Acciones</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="asignatura in asignaturas" :key="asignatura.id" class="text-xs text-gray-800 border-b border-gray-300">
                  <td class="py-2 px-4">{{ asignatura.nombre }}</td>
                  <td class="py-2 px-4 text-center">{{ asignatura.es_optativa ? 'Sí' : 'No' }}</td>
                  <td class="py-2 px-4 text-center">{{ asignatura.es_tecnica ? 'Sí' : 'No' }}</td>
                  <td>{{  asignatura.especialidad_detalle? asignatura.especialidad_detalle.nombre : '-' }}</td>
                  <td class="py-2 px-4 text-center">
                    <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                      <button @click="abrirFormularioEditar(asignatura)"
                        class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                        title="Editar" aria-label="Editar asignatura">
                        <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                      </button>
                      <button @click="confirmarEliminar(asignatura)"
                        class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                        title="Eliminar" aria-label="Eliminar asignatura">
                        <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <div class="flex flex-wrap justify-center items-center gap-2 mt-4">
        <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 }">
          <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
        </button>
        <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
        <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || asignaturas.length === 0"
          @click="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || asignaturas.length === 0 }">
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

<style scoped>
table {
  font-size: 0.75rem;
  min-width: max-content;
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

<script setup>
import { ref, onMounted, watch } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import FormularioAsignatura from '../components/asignaturas/FormularioAsignatura.vue';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import Notificacion from '../components/Notificacion.vue';
import asignaturaService from '../services/asignaturaService';
import editIcon from '../assets/icons/edit-icon.ico';
import deleteIcon from '../assets/icons/delete-icon.ico';
import backArrowIcon from '../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico';

const visibleForm = ref(false);
const visibleConfirmationView = ref(false);
const visibleNotification = ref(false);
const mode = ref('create');
const pendingAction = ref('');
const asignaturas = ref([]);
const asignaturaEliminar = ref(null);
const totalPages = ref(0);
const currentPage = ref(1);
const asignaturaData = ref({});
const search = ref('');
const loading = ref(true);
const errorLoading = ref(false);
const confirmationMessage = ref('');
const notificationMessage = ref('');
const notificationType = ref('');

onMounted(() => {
  loadAsignaturas(1);
});

let debouncerTimer = null;
watch(() => search.value, (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await loadAsignaturas(1, newSearch);
  }, 900);
});

const loadAsignaturas = async (page, query = null) => {
  const result = await asignaturaService.getAsignaturas(page, query);
  asignaturas.value = result.asignaturas;
  totalPages.value = result.totalPages;
  currentPage.value = page;
  if (!result.success) {
    loading.value = false;
    errorLoading.value = true;
  } else {
    loading.value = false;
  }
};

const abrirFormularioNuevo = () => {
  visibleForm.value = true;
  mode.value = 'create';
  asignaturaData.value = {};
};

const abrirFormularioEditar = (asignatura) => {
  visibleForm.value = true;
  mode.value = 'update';
  asignaturaData.value = asignatura;
};

const confirmarEliminar = (asignatura) => {
  pendingAction.value = 'eliminar';
  asignaturaEliminar.value = asignatura;
  confirmationMessage.value = '¿Seguro que deseas eliminar esta asignatura?';
  visibleConfirmationView.value = true;
};

const handleConfirmationResponse = async (response) => {
  visibleConfirmationView.value = false;
  if (!response) return;
  const result = await asignaturaService.deleteAsignatura(asignaturaEliminar.value.id);
  handleNotification(result);
  if (result) await loadAsignaturas(currentPage.value);
};

const handleCloseForm = async (success) => {
  visibleForm.value = false;
  handleNotification(success);
  if (success) await loadAsignaturas(currentPage.value);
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

function nextPage() {
  if (currentPage.value < totalPages.value) loadAsignaturas(currentPage.value + 1);
}

function prevPage() {
  if (currentPage.value > 1) loadAsignaturas(currentPage.value - 1);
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
    display: block;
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
