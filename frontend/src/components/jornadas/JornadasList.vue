<template>
  <!-- Contenedor principal de la vista de jornadas -->
<div class="w-full max-w-4xl p-6 mt-4">
  <!-- Título de la sección -->
  <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
    Registro de jornadas
  </h2>
  <!-- Sección de búsqueda y botón para nueva jornada -->
  <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
    <!-- Input de búsqueda -->
    <input
      v-model="search"
      type="text"
      placeholder="Buscar jornadas"
      class="base-input w-full md:w-2/5 border-2 border-gray-400"
      maxlength="150"
    />
    <!-- Botón para abrir el formulario de nueva jornada -->
    <button
      @click="abrirFormulario()"
      class="base-button py-2 text-sm px-3 hover:scale-100"
    >
      + Nueva jornada
    </button>
  </section>
  <!-- Tabla de jornadas -->
  <section class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
    <table class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
      <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
        <tr>
          <th class="py-2 px-4">ID</th>
          <th class="py-2 px-4">Nombre</th>
          <th class="py-2 px-4">Hora Inicio</th>
          <th class="py-2 px-4">Hora Finalización</th>
          <th class="py-2 px-4">Activo</th>
          <th class="py-2 px-4">Acciones</th>
        </tr>
      </thead>
      <tbody>
        <!-- Mensaje cuando no hay jornadas -->
        <tr v-if="!loading && jornadas.length === 0">
          <td colspan="6" class="text-center py-6 text-gray-500">No hay jornadas para mostrar.</td>
        </tr>
        <!-- Fila por cada jornada -->
        <tr v-else v-for="jornada in jornadas" :key="jornada.id"
          class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-2 md:mb-0 align-top">
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="ID">{{ jornada.id }}</td>
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Nombre">{{ jornada.nombre }}</td>
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Hora Inicio">{{ jornada.hora_inicio }}</td>
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Hora Finalización">{{ jornada.hora_finalizacion }}</td>
          <td class="py-2 px-4 block md:table-cell font-normal" data-label="Activo">
            <span :class="jornada.activo ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-2 py-1 rounded text-xs font-semibold">
              {{ jornada.activo ? 'Sí' : 'No' }}
            </span>
          </td>
          <!-- Acciones: editar y eliminar -->
          <td class="py-2 px-4 block md:table-cell" data-label="Acciones">
            <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
              <!-- Botón editar -->
              <button @click="abrirFormulario(jornada)"
                class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                title="Editar" aria-label="Editar jornada" :disabled="loading">
                <img :src="editIcon" class="w-7 h-7" alt="Editar" />
              </button>
              <!-- Botón eliminar -->
              <button @click="abrirEliminar(jornada)"
                class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                title="Eliminar" aria-label="Eliminar jornada" :disabled="loading">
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
  <!-- Formulario de jornadas (crear/editar) -->
  <JornadasForm
    v-if="mostrarFormulario"
    :jornada="jornadaSeleccionada"
    @close="cerrarFormulario"
    @saved="() => cargarJornadas(currentPage, search)"
  />
  <!-- Diálogo de confirmación de eliminación -->
  <JornadasDeleteDialog
    v-if="mostrarEliminar"
    :jornada="jornadaSeleccionada"
    @close="cerrarEliminar"
    @deleted="() => cargarJornadas(currentPage, search)"
  />
  <!-- Paginación -->
  <div class="flex justify-center items-center gap-2 mt-4">
    <button class="px-3 py-1 rounded" :disabled="currentPage === 1 || loading" @click="prevPage"
      :class="{ 'cursor-not-allowed': currentPage === 1 || loading }">
      <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
    </button>
    <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
    <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || jornadas.length === 0 || loading"
      @click="nextPage"
      :class="{ 'cursor-not-allowed': currentPage >= totalPages || jornadas.length === 0 || loading }">
      <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
    </button>
  </div>
</div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import JornadasForm from './JornadasForm.vue';
import JornadasDeleteDialog from './JornadasDeleteDialog.vue';
import jornadaService from '@/services/jornadaService';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';
import editIcon from '@/assets/icons/edit-icon.ico';
import deleteIcon from '@/assets/icons/delete-icon.ico';

const jornadas = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const jornadaSeleccionada = ref(null);
const search = ref('');
const totalPages = ref(1);
const currentPage = ref(1);
const loading = ref(true);

function abrirFormulario(jornada = null) {
  jornadaSeleccionada.value = jornada;
  mostrarFormulario.value = true;
}

function cerrarFormulario() {
  mostrarFormulario.value = false;
  jornadaSeleccionada.value = null;
}

function abrirEliminar(jornada) {
  jornadaSeleccionada.value = jornada;
  mostrarEliminar.value = true;
}

function cerrarEliminar() {
  mostrarEliminar.value = false;
  jornadaSeleccionada.value = null;
}

const cargarJornadas = async (page = 1, query = null) => {
  loading.value = true;
  const res = await jornadaService.getJornadas(page, query);
  jornadas.value = res.jornadas;
  totalPages.value = res.totalPages;
  currentPage.value = page;
  loading.value = false;
};

onMounted(() => cargarJornadas(1));

watch(search, (newSearch) => {
  setTimeout(() => cargarJornadas(1, newSearch), 900);
});

function nextPage() {
  if (currentPage.value < totalPages.value) cargarJornadas(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) cargarJornadas(currentPage.value - 1, search.value);
}
</script>
