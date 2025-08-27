<template>
  <div class="w-full mx-auto p-0 m-0 justify-center">
    <Teleport to="body">
      <div v-if="visibleForm" class="fixed inset-0 z-[9999] bg-black bg-opacity-50 flex items-center justify-center">
        <FormularioCurso 
          :mode="mode"
          :visibleForm="visibleForm"
          :cursoData="cursoData"
          @success="handleCloseForm"
          @shouldReload="loadCursos(currentPage)" />
      </div>
    </Teleport>

    <section id="curso-content" >
      <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Registro de cursos
      </h2>

      <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
        <input class="base-input w-full md:w-2/5 border-2 border-gray-400" 
          maxlength="150"
          type="text"
          placeholder="Buscar cursos (eg: nombre)"
          v-model="search" />
        <button class="base-button py-2 text-sm px-3 hover:scale-100" @click="abrirFormularioNuevo">
          + Nuevo curso
        </button>
      </section>

      <section class="w-full px-3 relative z-[1]">
        <div v-if="loading" class="text-center py-8">Cargando cursos...</div>
        <div v-else-if="errorLoading" class="text-red-500 text-center py-8">Error al cargar los cursos</div>
        <div v-else>
          <div class="block sm:hidden">
            <div class="relative overflow-x-auto shadow-md sm:rounded-lg">
              <div class="block w-full py-2 align-middle">
                <div class="overflow-y-auto max-h-[80vh]">
                  <table class="w-full divide-y divide-gray-200 border border-gray-300">
                    <thead class="bg-gray-100 text-sm">
                      <tr>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Nombre</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Subnivel</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                      </tr>
                    </thead>
                    <tbody class="bg-white divide-y divide-gray-200">
                      <tr v-if="cursos.length === 0">
                        <td colspan="4" class="text-center py-6 text-gray-500">No hay cursos para mostrar.</td>
                      </tr>
                      <tr v-else v-for="curso in cursos" :key="curso.id" class="text-xs text-gray-800 border-b border-gray-300">
                        <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">{{ curso.nombre }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ curso.subnivel || 'Ninguno' }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                          <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                            <button @click="abrirFormularioEditar(curso)"
                              class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                              title="Editar" aria-label="Editar curso">
                              <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                            </button>
                            <button @click="confirmarEliminar(curso)"
                              class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                              title="Eliminar" aria-label="Eliminar curso">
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
            <div class="w-full mx-auto py-6 px-3 ">
              <table class="w-full bg-white shadow-xl rounded-lg overflow-hidden">
                <thead class="bg-gray-100 text-sm">
                  <tr>
                    <th class="py-2 px-4">Nombre</th>
                    <th class="py-2 px-4 text-center">Subnivel</th>
                    <th class="py-2 px-4 text-center">Acciones</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-if="cursos.length === 0">
                    <td colspan="4" class="text-center py-6 text-gray-500">No hay cursos para mostrar.</td>
                  </tr>
                  <tr v-else v-for="curso in cursos" :key="curso.id" class="text-xs text-gray-800 border-b border-gray-300">
                    <td class="py-2 px-4">{{ curso.nombre }}</td>
                    <td class="py-2 px-4 text-center">{{ curso.subnivel || 'Ninguno' }}</td>
                    <td class="py-2 px-4 text-center">
                      <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                        <button @click="abrirFormularioEditar(curso)"
                          class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                          title="Editar" aria-label="Editar curso">
                          <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                        </button>
                        <button @click="confirmarEliminar(curso)"
                          class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                          title="Eliminar" aria-label="Eliminar curso">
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

      <div class="flex flex-wrap justify-center items-center gap-2 mt-4">
        <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 }">
          <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
        </button>
        <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
        <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || cursos.length === 0"
          @click="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || cursos.length === 0 }">
          <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
        </button>
      </div>
    </section>

    <Teleport to="body">
     <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <VentanaConfirmacion
        :message="confirmationMessage"
        confirmText="Eliminar"
        cancelText="Cancelar"
        @response="handleConfirmationResponse"
      />
    </div>
    </Teleport>

    <Teleport to="body">
      <div v-if="visibleNotification" class="fixed top-3 right-3 z-[10001]">
        <Notificacion :message="notificationMessage" :type="notificationType" @close-notification="visibleNotification = false" />
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import FormularioCurso from '../components/cursos/FormularioCurso.vue';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import Notificacion from '../components/Notificacion.vue';
import cursoService from '../services/cursoService';
import editIcon from '../assets/icons/edit-icon.ico';
import deleteIcon from '../assets/icons/delete-icon.ico';
import backArrowIcon from '../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico';

const visibleForm = ref(false);
const visibleConfirmationView = ref(false);
const visibleNotification = ref(false);
const mode = ref('create');
const pendingAction = ref('');
const cursos = ref([]);
const cursoEliminar = ref(null);
const totalPages = ref(0);
const currentPage = ref(1);
const cursoData = ref({});
const search = ref('');
const loading = ref(true);
const errorLoading = ref(false);
const confirmationMessage = ref('');
const notificationMessage = ref('');
const notificationType = ref('');

onMounted(() => {
  loadCursos(1);
});

let debouncerTimer = null;
watch(() => search.value, (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer =setTimeout(async () => {
    await loadCursos(1, newSearch);
  }, 900);
});

const loadCursos = async (page, query = null) => {
  const result = await cursoService.getCursos(page, query);
  cursos.value = result.cursos;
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
  cursoData.value = {};
};

const abrirFormularioEditar = (curso) => {
  visibleForm.value = true;
  mode.value = 'update';
  cursoData.value = curso;
};

const confirmarEliminar = (curso) => {
  pendingAction.value = 'eliminar';
  cursoEliminar.value = curso;
  confirmationMessage.value = '¿Seguro que deseas eliminar este curso?';
  visibleConfirmationView.value = true;
};

const handleConfirmationResponse = async (response) => {
  visibleConfirmationView.value = false;
  if (!response) return;
  const result = await cursoService.deleteCurso(cursoEliminar.value.id);
  handleNotification(result);
  if (result) await loadCursos(currentPage.value);
};

const handleCloseForm = async (success) => {
  visibleForm.value = false;
  handleNotification(success);
  if (success) await loadCursos(currentPage.value);
};

function handleNotification(result, message) {
  visibleNotification.value = true;
  if (result) {
    notificationType.value = 'success';
    notificationMessage.value = message || 'Datos guardados correctamente';
  } else if (result === false) {
    notificationType.value = 'error';
    notificationMessage.value = message || 'Error al guardar los datos';
  } else {
    visibleNotification.value = false;
  }
}

function nextPage() {
  if (currentPage.value < totalPages.value) loadCursos(currentPage.value + 1);
}

function prevPage() {
  if (currentPage.value > 1) loadCursos(currentPage.value - 1);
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
