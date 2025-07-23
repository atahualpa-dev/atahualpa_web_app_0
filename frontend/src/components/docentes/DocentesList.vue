<template>
  <!-- Contenedor principal de la vista de docentes -->
<div class="w-full max-w-4xl p-6 mt-4">
  <!-- Título de la sección -->
  <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
    Registro de docentes
  </h2>
  <!-- Sección de búsqueda y botón para nuevo docente -->
  <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
    <!-- Input de búsqueda -->
    <input
      v-model="search"
      type="text"
      placeholder="Buscar docentes"
      class="base-input w-full md:w-2/5 border-2 border-gray-400"
      maxlength="150"
    />
    <!-- Botón para abrir el formulario de nuevo docente -->
    <button
      @click="abrirFormulario()"
      class="base-button py-2 text-sm px-3 hover:scale-100"
    >
      + Nuevo docente
    </button>
  </section>
  <!-- Tabla de docentes -->
  <section class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
    <table class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
      <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
        <tr>
          <th class="py-2 px-4">Cédula</th>
          <th class="py-2 px-4">Primer Nombre</th>
          <th class="py-2 px-4">Apellido Paterno</th>
          <th class="py-2 px-4">Correo</th>
          <th class="py-2 px-4">Categoría</th>
          <th class="py-2 px-4">Acciones</th>
        </tr>
      </thead>
      <tbody>
        <!-- Mensaje cuando no hay docentes -->
        <tr v-if="!loading && docentes.length === 0">
          <td colspan="6" class="text-center py-6 text-gray-500">No hay docentes para mostrar.</td>
        </tr>
        <!-- Fila por cada docente -->
        <tr v-else v-for="docente in docentes" :key="docente.id"
          class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-2 md:mb-0 align-top">
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Cédula">{{ docente.cedula }}</td>
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Primer Nombre">{{ docente.primer_nombre }}</td>
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Apellido Paterno">{{ docente.apellido_paterno }}</td>
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Correo">{{ docente.correo_electronico }}</td>
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Categoría">
            <span class="bg-blue-100 text-blue-800 px-2 py-1 rounded text-xs font-semibold">
              {{ docente.categoria }}
            </span>
          </td>
          <!-- Acciones: editar y eliminar -->
          <td class="py-2 px-4 block md:table-cell" data-label="Acciones">
            <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
              <!-- Botón editar -->
              <button @click="abrirFormulario(docente)"
                class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                title="Editar" aria-label="Editar docente" :disabled="loading">
                <img :src="editIcon" class="w-7 h-7" alt="Editar" />
              </button>
              <!-- Botón eliminar -->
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
  <div class="flex justify-center items-center gap-2 mt-4">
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

watch(search, (newSearch) => {
  setTimeout(() => cargarDocentes(1, newSearch), 900);
});

function nextPage() {
  if (currentPage.value < totalPages.value) cargarDocentes(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) cargarDocentes(currentPage.value - 1, search.value);
}
</script>