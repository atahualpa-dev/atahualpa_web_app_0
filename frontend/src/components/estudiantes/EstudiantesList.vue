<template>
  <!-- Contenedor principal de la vista de estudiantes -->
  <div class="w-full ">
    <!-- Título de la sección -->
    <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
      Registro de estudiantes
    </h2>
    <!-- Sección de búsqueda y botón para nuevo estudiante -->
    <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
      <!-- Input de búsqueda -->
      <input
        v-model="search"
        type="text"
        placeholder="Buscar estudiantes"
        class="base-input w-full md:w-2/5 border-2 border-gray-400"
        maxlength="150"
      />
      <!-- Botón para abrir el formulario de nuevo estudiante -->
      <button
        @click="abrirFormulario()"
        class="base-button py-2 text-sm px-3 hover:scale-100"
      >
        + Nuevo estudiante
      </button>
    </section>
    <!-- Tabla de estudiantes -->
    <section class="w-full px-3 relative z-[1]">
      <!-- Mensaje visual si no hay datos registrados -->
      <div v-if="!loading && estudiantes.length === 0" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center mx-auto">
        <div class="flex justify-center mb-4">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
          </svg>
        </div>
        <h3 class="text-xl font-semibold text-gray-800 mb-2">No existen datos registrados</h3>
        <p class="text-gray-600 mb-4">No hay estudiantes para mostrar en este momento.</p>
      </div>
      <!-- Tabla con scroll SOLO en móviles -->
      <div v-if="estudiantes.length > 0" class="block md:hidden">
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
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Teléfono</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Representante</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                  </tr>
                </thead>
                <tbody class="bg-white divide-y divide-gray-200">
                  <tr v-for="estudiante in estudiantes" :key="estudiante.id" :class="{'bg-gray-100': estudiante.id % 2 === 0}">
                    <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">{{ estudiante.cedula }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ estudiante.primer_nombre }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ estudiante.apellido_paterno }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ estudiante.correo_electronico }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ estudiante.telefono }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">
                      <span v-if="estudiante.representante_detalle">
                        {{ estudiante.representante_detalle.primer_nombre }} {{ estudiante.representante_detalle.apellido_paterno }}
                      </span>
                      <span v-else>
                        <pre class="text-xs text-orange-600">{{ estudiante }}</pre>
                      </span>
                    </td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                      <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                        <button @click="abrirFormulario(estudiante)"
                          class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                          title="Editar" aria-label="Editar estudiante" :disabled="loading">
                          <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                        </button>
                        <button @click="abrirEliminar(estudiante)"
                          class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                          title="Eliminar" aria-label="Eliminar estudiante" :disabled="loading">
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
      <div v-if="estudiantes.length > 0" class="hidden md:block">
        <div class="w-full py-6 px-3 overflow-x-auto">
          <table class="w-full bg-white shadow-xl rounded-lg ">
            <thead class="bg-gray-100 text-sm">
              <tr>
                <th class="py-2 px-1">Cédula</th>
                <th class="py-2 px-1">Nombres</th>
                <th class="py-2 px-1">Apellidos</th>
                <th class="py-2 px-1">Correo</th>
                <th class="py-2 px-1">Teléfono</th>
                <th class="py-2 px-1">Representante</th>
                <th class="py-2 px-1">Acciones</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="estudiante in estudiantes" :key="estudiante.id" class="text-xs text-gray-800 border-b border-gray-300">
                <td class="py-2 px-2">{{ estudiante.cedula }}</td>
                <td class="py-2 px-2">{{ `${estudiante.primer_nombre} ${estudiante.segundo_nombre ? estudiante.segundo_nombre : ''}` }}</td>
                <td class="py-2 px-2">{{ `${estudiante.apellido_paterno} ${estudiante.apellido_materno ? estudiante.apellido_materno : ''}` }}</td>
                <td class="py-2 px-2">{{ estudiante.correo_electronico }}</td>
                <td class="py-2 px-2">{{ estudiante.telefono }}</td>
                <td class="py-2 px-2">
                  <span v-if="estudiante.representante_detalle"  class="font-semibold bg-gray-200 rounded-xl px-1 py-1">
                    {{ estudiante.representante_detalle.primer_nombre }} {{ estudiante.representante_detalle.apellido_paterno }}
                  </span>
                  <span v-else>
                    <pre class="text-xs text-orange-600">{{ estudiante }}</pre>
                  </span>
                </td>
                <td class="py-2 px-2">
                  <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                    <button @click="abrirFormulario(estudiante)"
                      class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                      title="Editar" aria-label="Editar estudiante" :disabled="loading">
                      <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                    </button>
                    <button @click="abrirEliminar(estudiante)"
                      class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                      title="Eliminar" aria-label="Eliminar estudiante" :disabled="loading">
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
    <!-- Formulario de estudiantes (crear/editar) -->
    <EstudiantesForm
      v-if="mostrarFormulario"
      :estudiante="estudianteSeleccionado"
      @close="cerrarFormulario"
      @saved="() => cargarEstudiantes(currentPage, search)"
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
    <!-- Modal de confirmación de guardado -->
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
      <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || estudiantes.length === 0 || loading"
        @click="nextPage"
        :class="{ 'cursor-not-allowed': currentPage >= totalPages || estudiantes.length === 0 || loading }">
        <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
      </button>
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
    min-width: 30px;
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
// Importaciones de Vue y componentes
import { ref, onMounted, watch } from 'vue';
import EstudiantesForm from './EstudiantesForm.vue';
import VentanaConfirmacion from '@/components/VentanaConfirmacion.vue';
import estudianteService from '@/services/estudiantes';
import representantesService from '@/services/representantes';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';
import editIcon from '@/assets/icons/edit-icon.ico';
import deleteIcon from '@/assets/icons/delete-icon.ico';
import Notificacion from '../Notificacion.vue'; 

// Estado reactivo principal
const estudiantes = ref([]); 
const representantes = ref([]); 
const mostrarFormulario = ref(false); 
const visibleConfirmationView = ref(false);
const confirmationMessage = ref('');
const errorDelete = ref('');
const estudianteSeleccionado = ref(null); 
const search = ref(''); 
const totalPages = ref(1); 
const currentPage = ref(1); 
const loading = ref(true); 
const visibleSaveConfirmation = ref(false);
const saveConfirmationMessage = ref('');
let pendingSaveData = null;
const visibleNotification = ref(false);
const notificationMessage = ref('');
const notificationType = ref('');

// Abre el formulario para crear o editar un estudiante
function abrirFormulario(estudiante = null) {
  estudianteSeleccionado.value = estudiante;
  mostrarFormulario.value = true;
}

// Cierra el formulario de estudiantes
function cerrarFormulario() {
  mostrarFormulario.value = false;
  estudianteSeleccionado.value = null;
}

// Cierra el diálogo de eliminación
function cerrarEliminar() {
  visibleConfirmationView.value = false;
  estudianteSeleccionado.value = null;
  errorDelete.value = '';
}

// Carga la lista de representantes para mapeo de nombres
const cargarRepresentantes = async () => {
  try {
    const res = await representantesService.list();
    representantes.value = Array.isArray(res.data.results) ? res.data.results : [];
  } catch (e) {
    representantes.value = [];
  }
};

// Carga la lista de estudiantes y mapea el nombre del representante
const cargarEstudiantes = async (page = 1, query = null) => {
  loading.value = true;
  const res = await estudianteService.getEstudiantes(page, query);
  // Si el backend no envía representante_detalle, lo mapeamos usando la lista de representantes
  estudiantes.value = res.estudiantes.map(est => {
    if (!est.representante_detalle && est.representante) {
      // Busca el representante por id (comparando como string por robustez)
      const rep = representantes.value.find(r => String(r.id) === String(est.representante));
      if (rep) {
        return {
          ...est,
          representante_detalle: {
            primer_nombre: rep.primer_nombre,
            apellido_paterno: rep.apellido_paterno
          }
        };
      }
    }
    return est;
  });
  totalPages.value = res.totalPages;
  currentPage.value = page;
  loading.value = false;
};

// Al montar el componente, carga representantes y estudiantes
onMounted(async () => {
  await cargarRepresentantes();
  await cargarEstudiantes(1);
});

// Observa cambios en la búsqueda y recarga estudiantes con debounce
let debouncerTimer = null;
watch(search, (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => await cargarEstudiantes(1, newSearch), 900);
});

// Paginación: siguiente página
function nextPage() {
  if (currentPage.value < totalPages.value) cargarEstudiantes(currentPage.value + 1, search.value);
}

// Paginación: página anterior
function prevPage() {
  if (currentPage.value > 1) cargarEstudiantes(currentPage.value - 1, search.value);
}

// Abre el diálogo de confirmación de eliminación
function abrirEliminar(estudiante) {
  estudianteSeleccionado.value = estudiante;
  confirmationMessage.value = `¿Estás seguro de que deseas eliminar el estudiante "${estudiante?.primer_nombre ?? ''} ${estudiante?.apellido_paterno ?? ''}"?`;
  visibleConfirmationView.value = true;
  errorDelete.value = '';
}

// Maneja la respuesta de confirmación de eliminación
const handleConfirmationResponse = async (response) => {
  if (!response) {
    cerrarEliminar();
    return;
  }
  errorDelete.value = '';
  try {
    await estudianteService.delete(estudianteSeleccionado.value.id);
    cerrarEliminar();
    await cargarEstudiantes(currentPage.value, search.value);
    handleNotification(true, 'Estudiante eliminado correctamente');
  } catch (e) {
    errorDelete.value = e?.message || 'Ocurrió un error al eliminar el estudiante.';
    handleNotification(false, 'Error al eliminar el estudiante');
  }
};

function onConfirmSave(data) {
  pendingSaveData = data;
  saveConfirmationMessage.value = '¿Deseas guardar los cambios realizados en el estudiante?';
  visibleSaveConfirmation.value = true;
}

async function handleSaveConfirmationResponse(response) {
  visibleSaveConfirmation.value = false;
  if (!response) {
    pendingSaveData = null;
    return;
  }
  try {
    await estudianteService.update(pendingSaveData.id, pendingSaveData);
    mostrarFormulario.value = false;
    pendingSaveData = null;
    await cargarEstudiantes(currentPage.value, search.value);
    handleNotification(true, 'Datos guardados correctamente');
  } catch (e) {
    // Maneja el error si lo deseas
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
