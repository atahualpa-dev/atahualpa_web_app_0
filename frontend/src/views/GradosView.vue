<template>
  <div class="w-full  mx-auto p-0 m-0 justify-center">
    <div v-if="visibleForm" class="fixed z-50 inset-0 bg-gray-200 md:ml-[25%] lg:ml-[20%] overflow-y-auto flex flex-col items-center gap-4 md:gap-8">
      <FormularioGrado
        :mode="mode"
        :grado="gradoData"
        :visibleForm="visibleForm"
        @success="handleCloseForm"
        @shouldReload="loadGrados(currentPage)"
      />
    </div>

    <!-- Contenido principal -->
    <section id="grado-content" >
      <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Registro de paralelos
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
      <section class="w-full px-3 relative z-[1]">
        <div v-if="loading" class="text-center py-8">Cargando grados...</div>
        <div v-else-if="errorLoading" class="text-red-500 text-center py-8">Error al cargar los grados</div>
        <div v-else>
          <div class="block sm:hidden">
            <div class="relative overflow-x-auto shadow-md sm:rounded-lg">
              <div class="block w-full py-2 align-middle">
                <div class="overflow-y-auto max-h-[80vh]">
                  <table class="w-full divide-y divide-gray-200 border border-gray-300">
                    <thead class="bg-gray-100 text-sm">
                      <tr>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Paralelo</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Curso</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Periodo</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Jornada</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Tutor</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">N° Estudiantes</th>
                        <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                      </tr>
                    </thead>
                    <tbody class="bg-white divide-y divide-gray-200">
                      <tr v-if="grados.length === 0">
                        <td colspan="6" class="text-center py-6 text-gray-500">No hay grados para mostrar.</td>
                      </tr>
                      <tr v-else v-for="grado in grados" :key="grado.id" :class="{'bg-gray-100': grado.id % 2 === 0}">
                        <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">{{ grado.paralelo }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ grado.curso_detalle?.nombre }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ grado.periodo_lectivo_detalle?.nombre }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ grado.jornada_detalle?.nombre }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                          <span class="font-semibold bg-gray-200 rounded-xl px-1 py-1">
                            {{ grado.docente_detalle? `${grado.docente_detalle?.primer_nombre} ${grado.docente_detalle?.apellido_paterno}`:'-'}}
                          </span>
                        </td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">{{ grado.nro_estudiantes }}</td>
                        <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                          <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                            <button @click="abrirFormularioEditar(grado)"
                              class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                              title="Editar" aria-label="Editar grado">
                              <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                            </button>
                            <button @click="confirmarEliminar(grado)"
                              class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                              title="Eliminar" aria-label="Eliminar grado">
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
            <div class="w-full py-6 px-3 overflow-x-auto">
              <table class="w-full bg-white shadow-xl rounded-lg overflow-hidden mx-auto">
                <thead class="bg-gray-100 text-sm">
                  <tr>
                    <th class="py-2 px-4">Paralelo</th>
                    <th class="py-2 px-4 text-center">Curso</th>
                    <th class="py-2 px-4 text-center">Periodo</th>
                    <th class="py-2 px-4 text-center">Jornada</th>
                    <th class="py-2 px-4 text-center">Tutor</th>
                    <th class="py-2 px-4 text-center">N° Estudiantes</th>
                    <th class="py-2 px-4 text-center">Acciones</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-if="grados.length === 0">
                    <td colspan="6" class="text-center py-6 text-gray-500">No hay grados para mostrar.</td>
                  </tr>
                  <tr v-else v-for="grado in grados" :key="grado.id" class="text-xs text-gray-800 border-b border-gray-300">
                    <td class="py-2 px-4">{{ grado.paralelo }}</td>
                    <td class="py-2 px-4 text-center">{{ grado.curso_detalle?.nombre }}</td>
                    <td class="py-2 px-4 text-center">{{ grado.periodo_lectivo_detalle?.nombre }}</td>
                    <td class="py-2 px-4 text-center">{{ grado.jornada_detalle?.nombre }}</td>
                    <td class="py-2 px-4 text-center">
                      <span class="font-semibold bg-gray-200 rounded-xl px-1 py-1">
                        {{ grado.docente_detalle? `${grado.docente_detalle?.primer_nombre} ${grado.docente_detalle?.apellido_paterno}`:'-'}}
                      </span>
                    </td>
                    <td class="py-2 px-4 text-center">{{ grado.nro_estudiantes }}</td>
                    <td class="py-2 px-4 text-center">
                      <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                        <button @click="abrirFormularioEditar(grado)"
                          class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                          title="Editar" aria-label="Editar grado">
                          <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                        </button>
                        <button @click="confirmarEliminar(grado)"
                          class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                          title="Eliminar" aria-label="Eliminar grado">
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

      <!-- Paginación -->
      <div class="flex flex-wrap justify-center items-center gap-2 mt-4">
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

    <Teleport to="body">
      <!-- Confirmación -->
      <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
        <VentanaConfirmacion
          :message="confirmationMessage"
          confirmText="Eliminar"
          cancelText="Cancelar"
          @response="handleConfirmationResponse"
        />
      </div>
    </Teleport>

    <!-- Notificación -->
    <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
      <Notificacion :message="notificationMessage" :type="notificationType" @close-notification="visibleNotification = false" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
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

let debouncerTimer = null;
watch(() => search.value, async (val) => {
  if (debouncerTimer) clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await loadGrados(1, val);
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
  console.log(grados.value);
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
    notificationMessage.value = message || 'Datos guardados correctamente';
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
