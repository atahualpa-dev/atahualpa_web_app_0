<template>
  <!-- Contenedor principal de la vista de docentes -->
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
    <!-- Tabla con scroll SOLO en móviles -->
    <div class="block md:hidden">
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
                <tr v-if="!loading && docentes.length === 0">
                  <td colspan="6" class="text-center py-6 text-gray-500">No hay docentes para mostrar.</td>
                </tr>
                <tr v-else v-for="docente in docentes" :key="docente.id" :class="{'bg-gray-100': docente.id % 2 === 0}">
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
    <div class="hidden md:block">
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
            <tr v-if="!loading && docentes.length === 0">
              <td colspan="6" class="text-center py-6 text-gray-500">No hay docentes para mostrar.</td>
            </tr>
            <tr v-else v-for="docente in docentes" :key="docente.id" class="text-xs text-gray-800 border-b border-gray-300">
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
    @saved="() => cargarDocentes(currentPage, search)"
  />
  <!-- Diálogo de confirmación de eliminación -->
  <DocentesDeleteDialog
    v-if="mostrarEliminar"
    :docente="docenteSeleccionado"
    @close="cerrarEliminar"
    @deleted="() => cargarDocentes(currentPage, search)"
  />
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
import DocentesDeleteDialog from './DocentesDeleteDialog.vue';
import docenteService from '@/services/docentes';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';
import editIcon from '@/assets/icons/edit-icon.ico';
import deleteIcon from '@/assets/icons/delete-icon.ico';

const docentes = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const docenteSeleccionado = ref(null);
const search = ref('');
const totalPages = ref(1);
const currentPage = ref(1);
const loading = ref(true);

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
  mostrarEliminar.value = true;
}

function cerrarEliminar() {
  mostrarEliminar.value = false;
  docenteSeleccionado.value = null;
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
</script>