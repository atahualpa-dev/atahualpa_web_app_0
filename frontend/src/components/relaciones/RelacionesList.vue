<template>
  <div class="w-full">
    <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
      Registro de relaciones laborales
    </h2>
    <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
      <input
        v-model="search"
        type="text"
        placeholder="Buscar relaciones laborales"
        class="base-input w-full md:w-2/5 border-2 border-gray-400"
        maxlength="150"
      />
      <button
        @click="abrirFormulario()"
        class="base-button py-2 text-sm px-3 hover:scale-100"
      >
        + Nueva relación
      </button>
    </section>
    <section class="min-w-full px-3 relative z-[1]">
      <!-- Mensaje visual si no hay datos registrados -->
      <div v-if="!loading && relaciones.length === 0" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center mx-auto">
        <div class="flex justify-center mb-4">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
          </svg>
        </div>
        <h3 class="text-xl font-semibold text-gray-800 mb-2">No existen datos registrados</h3>
        <p class="text-gray-600 mb-4">No hay relaciones laborales para mostrar en este momento.</p>
      </div>
      <!-- Tabla con scroll SOLO en móviles -->
      <div v-if="relaciones.length > 0" class="block sm:hidden">
        <div class="relative overflow-x-auto shadow-md sm:rounded-lg">
          <div class="block w-full py-1 align-middle">
            <div class="overflow-y-auto max-h-[80vh]">
              <table class="w-full divide-y divide-gray-200 border border-gray-300">
                <thead class="bg-gray-100 text-sm">
                  <tr>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Nombre</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Activo</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                  </tr>
                </thead>
                <tbody class="bg-white divide-y divide-gray-200">
                  <tr v-for="relacion in relaciones" :key="relacion.id" :class="{'bg-gray-100': relacion.id % 2 === 0}">
                    <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">{{ relacion.nombre }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">
                      <span :class="relacion.activo ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-2 py-1 rounded text-xs font-semibold">
                        {{ relacion.activo ? 'Sí' : 'No' }}
                      </span>
                    </td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                      <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                        <button @click="abrirFormulario(relacion)"
                          class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                          title="Editar" aria-label="Editar relación laboral" :disabled="loading">
                          <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                        </button>
                        <button @click="abrirEliminar(relacion)"
                          class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                          title="Eliminar" aria-label="Eliminar relación laboral" :disabled="loading">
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
      <div v-if="relaciones.length > 0" class="hidden sm:block">
        <div class="w-full mx-auto py-6 px-3 flex justify-center">
          <table class="w-full bg-white shadow-xl rounded-lg overflow-hidden">
            <thead class="bg-gray-100 text-sm">
              <tr>
                <th class="py-2 px-4">Nombre</th>
                <th class="py-2 px-4">Activo</th>
                <th class="py-2 px-4">Acciones</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="relacion in relaciones" :key="relacion.id" class="text-xs text-gray-800 border-b border-gray-300">
                <td class="py-2 px-4">{{ relacion.nombre }}</td>
                <td class="py-2 px-4">
                  <span :class="relacion.activo ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-2 py-1 rounded text-xs font-semibold">
                    {{ relacion.activo ? 'Sí' : 'No' }}
                  </span>
                </td>
                <td class="py-2 px-4">
                  <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                    <button @click="abrirFormulario(relacion)"
                      class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                      title="Editar" aria-label="Editar relación laboral" :disabled="loading">
                      <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                    </button>
                    <button @click="abrirEliminar(relacion)"
                      class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                      title="Eliminar" aria-label="Eliminar relación laboral" :disabled="loading">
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
    <div v-if="loading" class="flex justify-center items-center py-8">
      <span class="loader"></span>
      <span class="ml-2 text-gray-500">Cargando...</span>
    </div>
    <div v-if="errorApi" class="text-center text-red-600 py-2">{{ errorApi }}</div>
    <RelacionesForm
      v-if="mostrarFormulario"
      :relacion="relacionSeleccionada"
      @close="cerrarFormulario"
      @saved="() => cargarRelaciones(currentPage, search)"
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
    <div class="flex flex-wrap justify-center items-center gap-2 mt-4">
      <button class="px-3 py-1 rounded" :disabled="currentPage === 1 || loading" @click="prevPage"
        :class="{ 'cursor-not-allowed': currentPage === 1 || loading }" aria-label="Página anterior">
        <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
      </button>
      <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
      <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || relaciones.length === 0 || loading"
        @click="nextPage"
        :class="{ 'cursor-not-allowed': currentPage >= totalPages || relaciones.length === 0 || loading }" aria-label="Página siguiente">
        <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
      </button>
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

<style scoped>
.loader {
  border: 2px solid #f3f3f3;
  border-top: 2px solid #3498db;
  border-radius: 50%;
  width: 24px;
  height: 24px;
  animation: spin 1s linear infinite;
  display: inline-block;
}
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>

<script setup>
import { ref, onMounted, watch } from 'vue';
import RelacionesForm from './RelacionesForm.vue';
import VentanaConfirmacion from '@/components/VentanaConfirmacion.vue';
import relacionesService from '@/services/relaciones';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';
import editIcon from '@/assets/icons/edit-icon.ico';
import deleteIcon from '@/assets/icons/delete-icon.ico';
import Notificacion from '../Notificacion.vue';

// Estado reactivo para la lista de relaciones y la UI
const relaciones = ref([]); // Lista de relaciones laborales
const mostrarFormulario = ref(false); // Controla la visibilidad del formulario
const visibleConfirmationView = ref(false);
const relacionSeleccionada = ref(null); // Relación seleccionada para editar/eliminar
const search = ref(''); // Término de búsqueda
const totalPages = ref(1); // Total de páginas para paginación
const currentPage = ref(1); // Página actual
const loading = ref(true); // Estado de carga
const errorApi = ref(''); // Mensaje de error de la API
const confirmationMessage = ref('');
const errorDelete = ref('');
const visibleSaveConfirmation = ref(false);
const saveConfirmationMessage = ref('');
let pendingSaveData = null;

const visibleNotification = ref(false);
const notificationMessage = ref('');
const notificationType = ref('');

// Abre el formulario para crear o editar una relación
function abrirFormulario(relacion = null) {
  relacionSeleccionada.value = relacion;
  mostrarFormulario.value = true;
}

// Cierra el formulario
function cerrarFormulario() {
  mostrarFormulario.value = false;
  relacionSeleccionada.value = null;
}

// Abre el diálogo de confirmación de borrado
function abrirEliminar(relacion) {
  relacionSeleccionada.value = relacion;
  confirmationMessage.value = `¿Estás seguro de que deseas eliminar la relación laboral "${relacion?.nombre ?? ''}"?`;
  visibleConfirmationView.value = true;
  errorDelete.value = '';
}

// Cierra el diálogo de borrado
function cerrarEliminar() {
  visibleConfirmationView.value = false;
  relacionSeleccionada.value = null;
  errorDelete.value = '';
}

// Carga la lista de relaciones laborales desde la API, con paginación y búsqueda
const cargarRelaciones = async (page = 1, query = null) => {
  loading.value = true;
  errorApi.value = '';
  try {
    const res = await relacionesService.getRelaciones(page, query);
    relaciones.value = res.relaciones;
    totalPages.value = res.totalPages;
    currentPage.value = page;
  } catch (e) {
    errorApi.value = e?.message || 'Error al cargar relaciones.';
    relaciones.value = [];
  } finally {
    loading.value = false;
  }
};

// Cargar relaciones al montar el componente
onMounted(() => cargarRelaciones(1));

// Recargar al cambiar el término de búsqueda (con debounce)
let debouncerTimer = null
watch(search, (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await cargarRelaciones(1, newSearch);
  }, 900);
});

// Ir a la página siguiente
function nextPage() {
  if (currentPage.value < totalPages.value) cargarRelaciones(currentPage.value + 1, search.value);
}

// Ir a la página anterior
function prevPage() {
  if (currentPage.value > 1) cargarRelaciones(currentPage.value - 1, search.value);
}

const handleConfirmationResponse = async (response) => {
  if (!response) {
    cerrarEliminar();
    return;
  }
  errorDelete.value = '';
  try {
    await relacionesService.delete(relacionSeleccionada.value.id);
    cerrarEliminar();
    await cargarRelaciones(currentPage.value, search.value);
    handleNotification(true, 'Relación eliminada correctamente');
  } catch (e) {
    errorDelete.value = e?.message || 'Ocurrió un error al eliminar la relación.';
    handleNotification(false, 'Error al eliminar la relación');
  }
};

function onConfirmSave(data) {
  pendingSaveData = data;
  saveConfirmationMessage.value = '¿Deseas guardar los cambios realizados en la relación laboral?';
  visibleSaveConfirmation.value = true;
}

async function handleSaveConfirmationResponse(response) {
  visibleSaveConfirmation.value = false;
  if (!response) {
    pendingSaveData = null;
    return;
  }
  try {
    const { id, ...payload } = pendingSaveData;
    await relacionesService.update(id, payload);
    mostrarFormulario.value = false;
    pendingSaveData = null;
    await cargarRelaciones(currentPage.value, search.value);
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
</script>