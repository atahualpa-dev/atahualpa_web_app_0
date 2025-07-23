<template>
  <div class="w-full max-w-4xl p-6 mt-4">
    <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
      Registro de especialidades
    </h2>
    <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
      <input
        v-model="search"
        type="text"
        placeholder="Buscar especialidades"
        class="base-input w-full md:w-2/5 border-2 border-gray-400"
        maxlength="150"
      />
      <button
        @click="abrirFormulario()"
        class="base-button py-2 text-sm px-3 hover:scale-100"
      >
        + Nueva especialidad
      </button>
    </section>
    <section class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
      <table class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
        <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
          <tr>
            <th class="py-2 px-4">ID</th>
            <th class="py-2 px-4">Nombre</th>
            <th class="py-2 px-4">Activo</th>
            <th class="py-2 px-4">Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-if="!loading && especialidades.length === 0">
            <td colspan="4" class="text-center py-6 text-gray-500">No hay especialidades para mostrar.</td>
          </tr>
          <tr v-else v-for="especialidad in especialidades" :key="especialidad.id"
            class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-2 md:mb-0 align-top">
            <td class="py-2 px-4 block md:table-cell font-normal" data-label="ID">{{ especialidad.id }}</td>
            <td class="py-2 px-4 block md:table-cell font-normal" data-label="Nombre">{{ especialidad.nombre }}</td>
            <td class="py-2 px-4 block md:table-cell font-normal" data-label="Activo">
              <span :class="especialidad.activo ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-2 py-1 rounded text-xs font-semibold">
                {{ especialidad.activo ? 'Sí' : 'No' }}
              </span>
            </td>
            <td class="py-2 px-4 block md:table-cell" data-label="Acciones">
              <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                <button @click="abrirFormulario(especialidad)"
                  class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                  title="Editar" aria-label="Editar especialidad" :disabled="loading">
                  <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                </button>
                <button @click="abrirEliminar(especialidad)"
                  class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                  title="Eliminar" aria-label="Eliminar especialidad" :disabled="loading">
                  <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </section>
    <div v-if="loading" class="flex justify-center items-center py-8">
      <span class="loader"></span>
      <span class="ml-2 text-gray-500">Cargando...</span>
    </div>
    <EspecialidadesForm
      v-if="mostrarFormulario"
      :especialidad="especialidadSeleccionada"
      @close="cerrarFormulario"
      @saved="() => cargarEspecialidades(currentPage, search)"
    />
    <EspecialidadesDeleteDialog
      v-if="mostrarEliminar"
      :especialidad="especialidadSeleccionada"
      @close="cerrarEliminar"
      @deleted="() => cargarEspecialidades(currentPage, search)"
    />
    <div class="flex justify-center items-center gap-2 mt-4">
      <button class="px-3 py-1 rounded" :disabled="currentPage === 1 || loading" @click="prevPage"
        :class="{ 'cursor-not-allowed': currentPage === 1 || loading }">
        <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
      </button>
      <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
      <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || especialidades.length === 0 || loading"
        @click="nextPage"
        :class="{ 'cursor-not-allowed': currentPage >= totalPages || especialidades.length === 0 || loading }">
        <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import EspecialidadesForm from './EspecialidadesForm.vue';
import EspecialidadesDeleteDialog from './EspecialidadesDeleteDialog.vue';
import especialidadesService from '@/services/especialidades';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';
import editIcon from '@/assets/icons/edit-icon.ico';
import deleteIcon from '@/assets/icons/delete-icon.ico';

const especialidades = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const especialidadSeleccionada = ref(null);
const search = ref('');
const totalPages = ref(1);
const currentPage = ref(1);
const loading = ref(true);

function abrirFormulario(especialidad = null) {
  especialidadSeleccionada.value = especialidad;
  mostrarFormulario.value = true;
}

function cerrarFormulario() {
  mostrarFormulario.value = false;
  especialidadSeleccionada.value = null;
}

function abrirEliminar(especialidad) {
  especialidadSeleccionada.value = especialidad;
  mostrarEliminar.value = true;
}

function cerrarEliminar() {
  mostrarEliminar.value = false;
  especialidadSeleccionada.value = null;
}

const cargarEspecialidades = async (page = 1, query = null) => {
  loading.value = true;
  const res = await especialidadesService.getEspecialidades(page, query);
  especialidades.value = res.especialidades;
  totalPages.value = res.totalPages;
  currentPage.value = page;
  loading.value = false;
};

onMounted(() => cargarEspecialidades(1));

watch(search, (newSearch) => {
  setTimeout(() => cargarEspecialidades(1, newSearch), 900);
});

function nextPage() {
  if (currentPage.value < totalPages.value) cargarEspecialidades(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) cargarEspecialidades(currentPage.value - 1, search.value);
}
</script>
