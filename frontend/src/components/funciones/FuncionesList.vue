<template>
  <div class="w-full max-w-4xl p-6 mt-4">
    <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
      Registro de funciones
    </h2>
    <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
      <input
        v-model="search"
        type="text"
        placeholder="Buscar funciones"
        class="base-input w-full md:w-2/5 border-2 border-gray-400"
        maxlength="150"
      />
      <button
        @click="abrirFormulario()"
        class="base-button py-2 text-sm px-3 hover:scale-100"
      >
        + Nueva función
      </button>
    </section>
    <section class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
      <table class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
        <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
          <tr>
            <th class="py-2 px-4">Nombre</th>
            <th class="py-2 px-4">Activo</th>
            <th class="py-2 px-4">Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-if="!loading && funciones.length === 0">
            <td colspan="3" class="text-center py-6 text-gray-500">No hay funciones para mostrar.</td>
          </tr>
          <tr v-else v-for="funcion in funciones" :key="funcion.id"
            class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-2 md:mb-0 align-top">
            <td class="py-2 px-4 block md:table-cell font-normal" data-label="Nombre">{{ funcion.nombre }}</td>
            <td class="py-2 px-4 block md:table-cell font-normal" data-label="Activo">
              <span :class="funcion.activo ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-2 py-1 rounded text-xs font-semibold">
                {{ funcion.activo ? 'Sí' : 'No' }}
              </span>
            </td>
            <td class="py-2 px-4 block md:table-cell" data-label="Acciones">
              <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                <button @click="abrirFormulario(funcion)"
                  class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                  title="Editar" aria-label="Editar función" :disabled="loading">
                  <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                </button>
                <button @click="abrirEliminar(funcion)"
                  class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                  title="Eliminar" aria-label="Eliminar función" :disabled="loading">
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
    <FuncionesForm
      v-if="mostrarFormulario"
      :funcion="funcionSeleccionada"
      @close="cerrarFormulario"
      @saved="() => cargarFunciones(currentPage, search)"
    />
    <FuncionesDeleteDialog
      v-if="mostrarEliminar"
      :funcion="funcionSeleccionada"
      @close="cerrarEliminar"
      @deleted="() => cargarFunciones(currentPage, search)"
    />
    <div class="flex justify-center items-center gap-2 mt-4">
      <button class="px-3 py-1 rounded" :disabled="currentPage === 1 || loading" @click="prevPage"
        :class="{ 'cursor-not-allowed': currentPage === 1 || loading }">
        <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
      </button>
      <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
      <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || funciones.length === 0 || loading"
        @click="nextPage"
        :class="{ 'cursor-not-allowed': currentPage >= totalPages || funciones.length === 0 || loading }">
        <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import FuncionesForm from './FuncionesForm.vue';
import FuncionesDeleteDialog from './FuncionesDeleteDialog.vue';
import funcionesService from '@/services/funciones';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';
import editIcon from '@/assets/icons/edit-icon.ico';
import deleteIcon from '@/assets/icons/delete-icon.ico';

const funciones = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const funcionSeleccionada = ref(null);
const search = ref('');
const totalPages = ref(1);
const currentPage = ref(1);
const loading = ref(true);

function abrirFormulario(funcion = null) {
  funcionSeleccionada.value = funcion;
  mostrarFormulario.value = true;
}

function cerrarFormulario() {
  mostrarFormulario.value = false;
  funcionSeleccionada.value = null;
}

function abrirEliminar(funcion) {
  funcionSeleccionada.value = funcion;
  mostrarEliminar.value = true;
}

function cerrarEliminar() {
  mostrarEliminar.value = false;
  funcionSeleccionada.value = null;
}

const cargarFunciones = async (page = 1, query = null) => {
  loading.value = true;
  const res = await funcionesService.getFunciones(page, query);
  funciones.value = res.funciones;
  totalPages.value = res.totalPages;
  currentPage.value = page;
  loading.value = false;
};

onMounted(() => cargarFunciones(1));

watch(search, (newSearch) => {
  setTimeout(() => cargarFunciones(1, newSearch), 900);
});

function nextPage() {
  if (currentPage.value < totalPages.value) cargarFunciones(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) cargarFunciones(currentPage.value - 1, search.value);
}
</script>