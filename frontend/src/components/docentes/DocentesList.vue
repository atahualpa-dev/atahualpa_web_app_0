<template>
  <div class="w-full ">
    <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
      Registro de docentes
    </h2>
    <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
      <input
        v-model="search"
        type="text"
        placeholder="Buscar docentes"
        class="base-input w-full md:w-2/5 border-2 border-gray-400"
        maxlength="150"
      />
      <button
        @click="abrirFormulario()"
        class="base-button py-2 text-sm px-3 hover:scale-100"
      >
        + Nuevo docente
      </button>
    </section>
    <section class="w-full px-3 relative z-[1]">
      <!-- Mensaje visual si no hay datos registrados -->
      <div v-if="!loading && docentes.length === 0" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center mx-auto">
        <div class="flex justify-center mb-4">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
          </svg>
        </div>
        <h3 class="text-xl font-semibold text-gray-800 mb-2">No existen datos registrados</h3>
        <p class="text-gray-600 mb-4">No hay docentes para mostrar en este momento.</p>
      </div>
      <!-- Tabla con scroll SOLO en móviles -->
      <div v-if="docentes.length > 0" class="block md:hidden">
        <div class="relative overflow-x-auto shadow-md sm:rounded-lg">
          <div class="block w-full py-2 align-middle">
            <div class="overflow-y-auto max-h-[80vh]">
              <table class="w-full divide-y divide-gray-200 border border-gray-300">
                <thead class="bg-gray-100 text-sm">
                  <tr>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Cédula</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Primer Nombre</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Apellido Paterno</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Correo</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Título</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Categoría</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                  </tr>
                </thead>
                <tbody class="bg-white divide-y divide-gray-200">
                  <tr v-for="docente in docentes" :key="docente.id" :class="{'bg-gray-100': docente.id % 2 === 0}">
                    <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">{{ docente.cedula }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ docente.primer_nombre }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ docente.apellido_paterno }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ docente.correo_electronico }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ docente.titulo }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">
                      <span class="bg-blue-100 text-blue-800 px-2 py-1 rounded text-xs font-semibold">
                        {{ docente.categoria }}
                      </span>
                    </td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                      <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                        <button @click="abrirFormulario(docente)"
                          class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                          title="Editar" aria-label="Editar docente" :disabled="loading">
                          <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                        </button>
                        <button @click="abrirEliminar(docente)"
                          class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                          title="Eliminar" aria-label="Eliminar docente" :disabled="loading">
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
      <div v-if="docentes.length > 0" class="hidden md:block">
        <div class="w-full py-6 px-3 overflow-x-auto">
          <table class="w-full bg-white shadow-xl rounded-lg overflow-hidden">
            <thead class="bg-gray-100 text-sm">
              <tr>
                <th class="py-2 px-4">Cédula</th>
                <th class="py-2 px-4">Primer Nombre</th>
                <th class="py-2 px-4">Apellido Paterno</th>
                <th class="py-2 px-4">Correo</th>
                <th class="py-2 px-4">Título</th>
                <th class="py-2 px-4">Especialidades</th>
                <th class="py-2 px-4">Horario</th>
                <th class="py-2 px-4">Categoría</th>
                <th class="py-2 px-4">Acciones</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="docente in docentes" :key="docente.id" class="text-xs text-gray-800 border-b border-gray-300">
                <td class="py-2 px-4">{{ docente.cedula }}</td>
                <td class="py-2 px-4">{{ docente.primer_nombre }}</td>
                <td class="py-2 px-4">{{ docente.apellido_paterno }}</td>
                <td class="py-2 px-4">{{ docente.correo_electronico }}</td>
                <td class="py-2 px-4">{{ docente.titulo }}</td>
                <td class="py-2 px-4 flex flex-col gap-1">
                  <span v-for="especialidad in docente.especialidades_detalle" :key="especialidad.id"
                    class="bg-gray-100  text-gray-800 px-2 py-1 rounded text-xs font-semibold">
                    {{ especialidad.nombre }}
                  </span>
                </td>
                <td class="py-2 px-4">{{ docente.horario }}</td>
                <td class="py-2 px-4">
                  <span class="bg-blue-100 text-blue-800 px-2 py-1 rounded text-xs font-semibold">
                    {{ docente.categoria }}
                  </span>
                </td>
                <td class="py-2 px-4">
                  <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                    <button @click="abrirFormulario(docente)"
                      class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                      title="Editar" aria-label="Editar docente" :disabled="loading">
                      <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                    </button>
                    <button @click="abrirEliminar(docente)"
                      class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                      title="Eliminar" aria-label="Eliminar docente" :disabled="loading">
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
    <!-- Loader de carga -->
    <div v-if="loading" class="flex justify-center items-center py-8">
      <span class="loader"></span>
      <span class="ml-2 text-gray-500">Cargando...</span>
    </div>
    <!-- Formulario de docentes (crear/editar) -->
    <DocentesForm
      v-if="mostrarFormulario"
      :docente="docenteSeleccionado"
      :mode="docenteSeleccionado ? 'update' : 'create'"
      @close="cerrarFormulario"
      @saved="handleSaved"
      @confirm-save="onConfirmSave"
    />
    <!-- Modal de confirmación de eliminación -->
    <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <VentanaConfirmacion
        :message="confirmationMessage"
        @response="handleConfirmationResponse"
      />
    </div>
    <div v-if="errorDelete" class="fixed inset-0 flex items-center justify-center z-50">
      <div class="bg-white rounded-lg shadow-lg p-4 max-w-md w-full text-center border border-red-300">
        <div class="text-xs text-red-600 mb-2">{{ errorDelete }}</div>
        <button @click="cerrarEliminar" class="mt-2 px-4 py-2 bg-gray-300 rounded">Cerrar</button>
      </div>
    </div>
    <!-- Modal de confirmación de guardado (actualización) -->
    <div v-if="visibleSaveConfirmation" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <VentanaConfirmacion
        :message="saveConfirmationMessage"
        confirmText="Guardar"
        cancelText="Cancelar"
        @response="handleSaveConfirmationResponse"
      />
    </div>
    <!-- Paginación -->
    <div class="flex flex-wrap justify-center items-center gap-2 mt-4">
      <button class="px-3 py-1 rounded" :disabled="currentPage === 1 || loading" @click="prevPage"
        :class="{ 'cursor-not-allowed': currentPage === 1 || loading }">
        <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
      </button>
      <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
      <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || docentes.length === 0 || loading"
        @click="nextPage"
        :class="{ 'cursor-not-allowed': currentPage >= totalPages || docentes.length === 0 || loading }">
        <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
      </button>
    </div>
    <!-- Notificación de éxito/error -->
    <Notificacion
      v-if="visibleNotification"
      :message="notificationMessage"
      :type="notificationType"
      @close-notification="visibleNotification = false"
    />
  </div>
</template>

<style scoped>
table {
  font-size: 0.75rem;
  min-width: max-content;
}

@media (max-width: 768px) {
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

@media (max-width: 768px) {
  thead {
    position: sticky;
    top: 0;
    z-index: 10;
  }
}
</style>

<script setup>
import { ref, onMounted, watch } from 'vue';
import DocentesForm from './DocentesForm.vue';
import VentanaConfirmacion from '@/components/VentanaConfirmacion.vue';
import docenteService from '@/services/docentes';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';
import editIcon from '@/assets/icons/edit-icon.ico';
import deleteIcon from '@/assets/icons/delete-icon.ico';
import Notificacion from '../Notificacion.vue';

const docentes = ref([]);
const mostrarFormulario = ref(false);
const visibleConfirmationView = ref(false);
const docenteSeleccionado = ref(null);
const search = ref('');
const totalPages = ref(1);
const currentPage = ref(1);
const loading = ref(true);
const confirmationMessage = ref('');
const errorDelete = ref('');
const visibleSaveConfirmation = ref(false);
const saveConfirmationMessage = ref('');
let pendingSaveData = null;

const visibleNotification = ref(false);
const notificationMessage = ref('');
const notificationType = ref('');

function abrirFormulario(docente = null) {
  docenteSeleccionado.value = docente;
  mostrarFormulario.value = true;
}

function cerrarFormulario() {
  mostrarFormulario.value = false;
  docenteSeleccionado.value = null;
}

function abrirEliminar(docente) {
  docenteSeleccionado.value = docente;
  confirmationMessage.value = `¿Estás seguro de que deseas eliminar el docente "${docente?.primer_nombre ?? ''} ${docente?.apellido_paterno ?? ''}"?`;
  visibleConfirmationView.value = true;
  errorDelete.value = '';
}

function cerrarEliminar() {
  visibleConfirmationView.value = false;
  docenteSeleccionado.value = null;
  errorDelete.value = '';
}

const cargarDocentes = async (page = 1, query = null) => {
  loading.value = true;
  const res = await docenteService.getDocentes(page, query);
  docentes.value = res.docentes;
  totalPages.value = res.totalPages;
  currentPage.value = page;
  loading.value = false;
};

onMounted(() => cargarDocentes(1));

let debouncerTimer = null;
watch(search, (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await cargarDocentes(1, newSearch);
  }, 900);
});

function nextPage() {
  if (currentPage.value < totalPages.value) cargarDocentes(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) cargarDocentes(currentPage.value - 1, search.value);
}

const handleConfirmationResponse = async (response) => {
  if (!response) {
    cerrarEliminar();
    return;
  }
  errorDelete.value = '';
  try {
    await docenteService.delete(docenteSeleccionado.value.id);
    cerrarEliminar();
    await cargarDocentes(currentPage.value, search.value);
    handleNotification(true, 'Docente eliminado correctamente');
  } catch (e) {
    errorDelete.value = e?.message || 'Ocurrió un error al eliminar el docente.';
    handleNotification(false, 'Error al eliminar el docente');
  }
};

async function handleSaveConfirmationResponse(response) {
  visibleSaveConfirmation.value = false;
  if (!response) {
    pendingSaveData = null;
    return;
  }
  try {
    const { id, ...payload } = pendingSaveData;
    await docenteService.update(docenteSeleccionado.value.id, payload);
    mostrarFormulario.value = false;
    pendingSaveData = null;
    await cargarDocentes(currentPage.value, search.value);
    handleNotification(true, 'Datos guardados correctamente');
  } catch (e) {
    handleNotification(false, 'Error al guardar los datos');
  }
}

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

function onConfirmSave(data) {
  pendingSaveData = data;
  saveConfirmationMessage.value = '¿Deseas guardar los cambios realizados en el docente?';
  visibleSaveConfirmation.value = true;
}

function handleSaved(result) {
  if (result && typeof result === 'object') {
    handleNotification(result.success, result.message);
  }
  cargarDocentes(currentPage.value, search.value);
}
</script>
