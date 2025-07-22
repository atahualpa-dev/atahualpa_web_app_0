<template>
  <div class="w-full max-w-4xl bg-white rounded-lg shadow-xl p-6 mt-4">
    <h2 class="base-h2 text-lg md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-blue-700">Estudiantes</h2>
    <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-4 mt-4">
      <input
        v-model="search"
        type="text"
        placeholder="Buscar por cédula, nombre o apellido paterno"
        class="w-full md:w-1/7 px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-200 transition"
      />
      <button
        @click="abrirFormulario()"
        class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition"
      >
        + Nuevo Estudiante
      </button>
    </div>
    <table class="min-w-full bg-gray-50 rounded-lg overflow-hidden">
      <thead class="bg-gray-200">
        <tr>
          <th class="px-4 py-2 text-left font-semibold">Cédula</th>
          <th class="px-4 py-2 text-left font-semibold">Primer Nombre</th>
          <th class="px-4 py-2 text-left font-semibold">Apellido Paterno</th>
          <th class="px-4 py-2 text-left font-semibold">Correo</th>
          <th class="px-4 py-2 text-left font-semibold">Teléfono</th>
          <th class="px-4 py-2 text-left font-semibold">Representante</th>
          <th class="px-4 py-2 text-left font-semibold">Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="estudiante in estudiantes"
          :key="estudiante.id"
          class="border-b hover:bg-gray-100 transition"
        >
          <td class="px-4 py-2">{{ estudiante.cedula }}</td>
          <td class="px-4 py-2">{{ estudiante.primer_nombre }}</td>
          <td class="px-4 py-2">{{ estudiante.apellido_paterno }}</td>
          <td class="px-4 py-2">{{ estudiante.correo_electronico }}</td>
          <td class="px-4 py-2">{{ estudiante.telefono }}</td>
          <td class="px-4 py-2">
            <span v-if="estudiante.representante_detalle">
              {{ estudiante.representante_detalle.nombre_completo }}
            </span>
            <span v-else class="text-gray-400 italic">Sin representante</span>
          </td>
          <td class="px-4 py-2 flex gap-2">
            <button
              @click="abrirFormulario(estudiante)"
              class="p-2 rounded bg-yellow-300 hover:bg-yellow-400 transition"
              title="Editar"
            >
              <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.232 5.232l3.536 3.536M9 13l6-6m2 2l-6 6m-2 2h2v2H7v-2h2z" />
              </svg>
            </button>
            <button
              @click="abrirEliminar(estudiante)"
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
    <div class="flex justify-center items-center gap-2 mt-4">
      <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
        :class="{ 'cursor-not-allowed': currentPage === 1 }">
        <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
      </button>
      <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
      <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || estudiantes.length === 0"
        @click="nextPage"
        :class="{ 'cursor-not-allowed': currentPage >= totalPages || estudiantes.length === 0 }">
        <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
      </button>
    </div>
    <EstudiantesForm
      v-if="mostrarFormulario"
      :estudiante="estudianteSeleccionado"
      @close="cerrarFormulario"
      @saved="() => cargarEstudiantes(currentPage, search)"
    />
    <EstudiantesDeleteDialog
      v-if="mostrarEliminar"
      :estudiante="estudianteSeleccionado"
      @close="cerrarEliminar"
      @deleted="() => cargarEstudiantes(currentPage, search)"
    />
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import EstudiantesForm from './EstudiantesForm.vue';
import EstudiantesDeleteDialog from './EstudiantesDeleteDialog.vue';
import estudianteService from '@/services/estudiantes';
import backArrowIcon from '@/assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '@/assets/icons/next-arrow-icon.ico';

const estudiantes = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const estudianteSeleccionado = ref(null);
const search = ref('');
const totalPages = ref(1);
const currentPage = ref(1);
const loading = ref(true);

function abrirFormulario(estudiante = null) {
  estudianteSeleccionado.value = estudiante;
  mostrarFormulario.value = true;
}

function cerrarFormulario() {
  mostrarFormulario.value = false;
  estudianteSeleccionado.value = null;
}

function abrirEliminar(estudiante) {
  estudianteSeleccionado.value = estudiante;
  mostrarEliminar.value = true;
}

function cerrarEliminar() {
  mostrarEliminar.value = false;
  estudianteSeleccionado.value = null;
}

const cargarEstudiantes = async (page = 1, query = null) => {
  loading.value = true;
  const res = await estudianteService.getEstudiantes(page, query);
  estudiantes.value = res.estudiantes;
  totalPages.value = res.totalPages;
  currentPage.value = page;
  loading.value = false;
};

onMounted(() => cargarEstudiantes(1));

watch(search, (newSearch) => {
  setTimeout(() => cargarEstudiantes(1, newSearch), 900);
});

function nextPage() {
  if (currentPage.value < totalPages.value) cargarEstudiantes(currentPage.value + 1, search.value);
}

function prevPage() {
  if (currentPage.value > 1) cargarEstudiantes(currentPage.value - 1, search.value);
}
</script>