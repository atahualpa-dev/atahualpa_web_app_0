<template>
  <div class="p-6 bg-gray-100 min-h-screen">
    <div class="bg-white rounded-lg shadow p-6">
      <!-- Encabezado estilo tarjeta -->
        <h2 class="base-h2 text-lg md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">Docentes</h2>
      <!-- Barra de búsqueda y botón -->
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
          + Nuevo Docente
        </button>
      </div>
      <table class="min-w-full bg-gray-50 rounded-lg overflow-hidden">
        <thead class="bg-gray-200">
          <tr>
            <th class="px-4 py-2 text-left font-semibold">Cédula</th>
            <th class="px-4 py-2 text-left font-semibold">Primer Nombre</th>
            <th class="px-4 py-2 text-left font-semibold">Apellido Paterno</th>
            <th class="px-4 py-2 text-left font-semibold">Correo</th>
            <th class="px-4 py-2 text-left font-semibold">Categoría</th>
            <th class="px-4 py-2 text-left font-semibold">Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="docente in docentesFiltrados"
            :key="docente.id"
            class="border-b hover:bg-gray-100 transition"
          >
            <td class="px-4 py-2">{{ docente.cedula }}</td>
            <td class="px-4 py-2">{{ docente.primer_nombre }}</td>
            <td class="px-4 py-2">{{ docente.apellido_paterno }}</td>
            <td class="px-4 py-2">{{ docente.correo_electronico }}</td>
            <td class="px-4 py-2">
              <span class="bg-blue-100 text-blue-800 px-2 py-1 rounded text-xs font-semibold">
                {{ docente.categoria }}
              </span>
            </td>
            <td class="px-4 py-2 flex gap-2">
              <button
                @click="abrirFormulario(docente)"
                class="p-2 rounded bg-yellow-300 hover:bg-yellow-400 transition"
                title="Editar"
              >
                <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.232 5.232l3.536 3.536M9 13l6-6m2 2l-6 6m-2 2h2v2H7v-2h2z" />
                </svg>
              </button>
              <button
                @click="abrirEliminar(docente)"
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
      <DocentesForm
        v-if="mostrarFormulario"
        :docente="docenteSeleccionado"
        @close="cerrarFormulario"
        @saved="cargarDocentes"
      />
      <DocentesDeleteDialog
        v-if="mostrarEliminar"
        :docente="docenteSeleccionado"
        @close="cerrarEliminar"
        @deleted="cargarDocentes"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import DocentesForm from './DocentesForm.vue';
import DocentesDeleteDialog from './DocentesDeleteDialog.vue';
import docenteService from '@/services/docentes';

const docentes = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const docenteSeleccionado = ref(null);
const search = ref('');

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

const cargarDocentes = async () => {
  try {
    const res = await docenteService.list();
    docentes.value = Array.isArray(res.data.results) ? res.data.results : [];
  } catch (e) {
    docentes.value = [];
  }
};

onMounted(cargarDocentes);

// Computed para filtrar docentes por cédula o apellido paterno
const docentesFiltrados = computed(() => {
  if (!search.value) return docentes.value;
  const term = search.value.toLowerCase();
  return docentes.value.filter(d =>
    (d.cedula && d.cedula.toLowerCase().includes(term)) ||
    (d.apellido_paterno && d.apellido_paterno.toLowerCase().includes(term)) ||
    (d.primer_nombre && d.primer_nombre.toLowerCase().includes(term))
  );
});
</script>