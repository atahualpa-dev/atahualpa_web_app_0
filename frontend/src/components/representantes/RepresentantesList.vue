<template>
  <div class="w-full">
    <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
      Registro de representantes
    </h2>
    <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
      <input
        v-model="search"
        type="text"
        placeholder="Buscar representantes"
        class="base-input w-full md:w-2/5 border-2 border-gray-400"
        maxlength="150"
      />
      <button
        @click="abrirFormulario()"
        class="base-button py-2 text-sm px-3 hover:scale-100"
      >
        + Nuevo representante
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
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Teléfono</th>
                    <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                  </tr>
                </thead>
                <tbody class="bg-white divide-y divide-gray-200">
                  <tr v-if="!loading && representantes.length === 0">
                    <td colspan="6" class="text-center py-6 text-gray-500">No hay representantes para mostrar.</td>
                  </tr>
                  <tr v-else v-for="representante in representantes" :key="representante.id" :class="{'bg-gray-100': representante.id % 2 === 0}">
                    <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">{{ representante.cedula }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ representante.primer_nombre }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ representante.apellido_paterno }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ representante.correo_electronico }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">{{ representante.telefono }}</td>
                    <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                      <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                        <button @click="abrirFormulario(representante)"
                          class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                          title="Editar" aria-label="Editar representante" :disabled="loading">
                          <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                        </button>
                        <button @click="abrirEliminar(representante)"
                          class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                          title="Eliminar" aria-label="Eliminar representante" :disabled="loading">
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
          <table class="w-full bg-white shadow-xl rounded-lg ">
            <thead class="bg-gray-100 text-sm">
              <tr>
                <th class="py-2 px-4">Cédula</th>
                <th class="py-2 px-4">Nombres</th>
                <th class="py-2 px-4">Apellidos</th>
                <th class="py-2 px-4">Correo</th>
                <th class="py-2 px-4">Teléfono</th>
                <th class="py-2 px-4">Acciones</th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="!loading && representantes.length === 0">
                <td colspan="6" class="text-center py-6 text-gray-500">No hay representantes para mostrar.</td>
              </tr>
              <tr v-else v-for="representante in representantes" :key="representante.id" class="text-xs text-gray-800 border-b border-gray-300">
                <td class="py-2 px-4">{{ representante.cedula }}</td>
                <td class="py-2 px-4">{{ `${representante.primer_nombre} ${representante.segundo_nombre ? representante.segundo_nombre : ''}` }}</td>
                <td class="py-2 px-4">{{  `${representante.apellido_paterno} ${representante.apellido_materno ? representante.apellido_materno : ''}` }}</td>
                <td class="py-2 px-4">{{ representante.correo_electronico }}</td>
                <td class="py-2 px-4">{{ representante.telefono }}</td>
                <td class="py-2 px-4">
                  <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                    <button @click="abrirFormulario(representante)"
                      class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                      title="Editar" aria-label="Editar representante" :disabled="loading">
                      <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                    </button>
                    <button @click="abrirEliminar(representante)"
                      class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                      title="Eliminar" aria-label="Eliminar representante" :disabled="loading">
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
    <div v-if="error" class="text-center text-red-600 py-4">{{ error }}</div>
    <div v-if="loading" class="flex justify-center items-center py-8">
      <span class="loader"></span>
      <span class="ml-2 text-gray-500">Cargando...</span>
    </div>
    <RepresentantesForm
      v-if="mostrarFormulario"
      :representante="representanteSeleccionado"
      @close="cerrarFormulario"
      @saved="() => cargarRepresentantes(currentPage, search)"
    />
    <RepresentantesDeleteDialog
      v-if="mostrarEliminar"
      :representante="representanteSeleccionado"
      @close="cerrarEliminar"
      @deleted="() => cargarRepresentantes(currentPage, search)"
    />
    <div class="flex flex-wrap justify-center items-center gap-2 mt-4">
      <button class="px-3 py-1 rounded" :disabled="currentPage === 1 || loading" @click="prevPage"
        :class="{ 'cursor-not-allowed': currentPage === 1 || loading }">
        <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
      </button>
      <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
      <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || representantes.length === 0 || loading"
        @click="nextPage"
        :class="{ 'cursor-not-allowed': currentPage >= totalPages || representantes.length === 0 || loading }">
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
import RepresentantesForm from './RepresentantesForm.vue';
import RepresentantesDeleteDialog from './RepresentantesDeleteDialog.vue';
import representantesService from '@/services/representantes';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';
import editIcon from '@/assets/icons/edit-icon.ico';
import deleteIcon from '@/assets/icons/delete-icon.ico';

const representantes = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const representanteSeleccionado = ref(null);
const search = ref('');
const totalPages = ref(1);
const currentPage = ref(1);
const loading = ref(true);
const error = ref('');

function abrirFormulario(representante = null) {
  representanteSeleccionado.value = representante;
  mostrarFormulario.value = true;
}

function cerrarFormulario() {
  mostrarFormulario.value = false;
  representanteSeleccionado.value = null;
}

function abrirEliminar(representante) {
  representanteSeleccionado.value = representante;
  mostrarEliminar.value = true;
}

function cerrarEliminar() {
  mostrarEliminar.value = false;
  representanteSeleccionado.value = null;
}

const cargarRepresentantes = async (page = 1, query = null) => {
  loading.value = true;
  error.value = '';
  try {
    const res = await representantesService.getRepresentantes(page, query);
    representantes.value = res.representantes;
    totalPages.value = res.totalPages;
    currentPage.value = page;
  } catch (e) {
    error.value = e?.message || 'Ocurrió un error al cargar los representantes.';
    representantes.value = [];
    totalPages.value = 1;
    currentPage.value = 1;
  } finally {
    loading.value = false;
  }
};

onMounted(() => cargarRepresentantes(1));

let debouncerTimer = null;
watch(search, (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => await cargarRepresentantes(1, newSearch), 900);
});

function nextPage() {
  if (currentPage.value < totalPages.value) cargarRepresentantes(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) cargarRepresentantes(currentPage.value - 1, search.value);
}
</script>