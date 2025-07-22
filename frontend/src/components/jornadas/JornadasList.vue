<template>
  <div class="w-full max-w-4xl bg-white rounded-lg shadow-xl p-6 mt-4">
    <h2 class="base-h2 text-lg md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-blue-700">Jornadas</h2>
    <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-4 mt-4">
      <input
        v-model="search"
        type="text"
        placeholder="Buscar por nombre"
        class="w-full md:w-1/7 px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-200 transition"
      />
      <button
        @click="abrirFormulario()"
        class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition"
      >
        + Nueva Jornada
      </button>
    </div>
    <table class="min-w-full bg-gray-50 rounded-lg overflow-hidden">
      <thead class="bg-gray-200">
        <tr>
          <th class="px-4 py-2 text-left font-semibold">ID</th>
          <th class="px-4 py-2 text-left font-semibold">Nombre</th>
          <th class="px-4 py-2 text-left font-semibold">Hora Inicio</th>
          <th class="px-4 py-2 text-left font-semibold">Hora Finalización</th>
          <th class="px-4 py-2 text-left font-semibold">Activo</th>
          <th class="px-4 py-2 text-left font-semibold">Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="jornada in jornadas"
          :key="jornada.id"
          class="border-b hover:bg-gray-100 transition"
        >
          <td class="px-4 py-2">{{ jornada.id }}</td>
          <td class="px-4 py-2">{{ jornada.nombre }}</td>
          <td class="px-4 py-2">{{ jornada.hora_inicio }}</td>
          <td class="px-4 py-2">{{ jornada.hora_finalizacion }}</td>
          <td class="px-4 py-2">
            <span :class="jornada.activo ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-2 py-1 rounded text-xs font-semibold">
              {{ jornada.activo ? 'Sí' : 'No' }}
            </span>
          </td>
          <td class="px-4 py-2 flex gap-2">
            <button
              @click="abrirFormulario(jornada)"
              class="p-2 rounded bg-yellow-300 hover:bg-yellow-400 transition"
              title="Editar"
            >
              <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.232 5.232l3.536 3.536M9 13l6-6m2 2l-6 6m-2 2h2v2H7v-2h2z" />
              </svg>
            </button>
            <button
              @click="abrirEliminar(jornada)"
              class="p-2 rounded bg-red-500 hover:bg-red-600 text-white transition"
              title="Eliminar"
            >
              <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </td>
        </tr>
      </tbody>
    </table>
    <JornadasForm
      v-if="mostrarFormulario"
      :jornada="jornadaSeleccionada"
      @close="cerrarFormulario"
      @saved="() => cargarJornadas(currentPage, search)"
    />
    <JornadasDeleteDialog
      v-if="mostrarEliminar"
      :jornada="jornadaSeleccionada"
      @close="cerrarEliminar"
      @deleted="() => cargarJornadas(currentPage, search)"
    />
    <div class="flex justify-center items-center gap-2 mt-4">
      <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
        :class="{ 'cursor-not-allowed': currentPage === 1 }">
        <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
      </button>
      <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
      <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || jornadas.length === 0"
        @click="nextPage"
        :class="{ 'cursor-not-allowed': currentPage >= totalPages || jornadas.length === 0 }">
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
