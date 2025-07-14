<template>
  <div class="p-6 bg-gray-100 min-h-screen">
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="base-h2 text-lg md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-blue-700">Funciones</h2>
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
          + Nueva Función
        </button>
      </div>
      <table class="min-w-full bg-gray-50 rounded-lg overflow-hidden">
        <thead class="bg-gray-200">
          <tr>
            <th class="px-4 py-2 text-left font-semibold">Nombre</th>
            <th class="px-4 py-2 text-left font-semibold">Activo</th>
            <th class="px-4 py-2 text-left font-semibold">Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="funcion in funcionesFiltradas"
            :key="funcion.id"
            class="border-b hover:bg-gray-100 transition"
          >
            <td class="px-4 py-2">{{ funcion.nombre }}</td>
            <td class="px-4 py-2">
              <span
                :class="funcion.activo ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'"
                class="px-2 py-1 rounded text-xs font-semibold"
              >
                {{ funcion.activo ? 'Sí' : 'No' }}
              </span>
            </td>
            <td class="px-4 py-2 flex gap-2">
              <button
                @click="abrirFormulario(funcion)"
                class="p-2 rounded bg-yellow-300 hover:bg-yellow-400 transition"
                title="Editar"
              >
                <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.232 5.232l3.536 3.536M9 13l6-6m2 2l-6 6m-2 2h2v2H7v-2h2z" />
                </svg>
              </button>
              <button
                @click="abrirEliminar(funcion)"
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
      <FuncionesForm
        v-if="mostrarFormulario"
        :funcion="funcionSeleccionada"
        @close="cerrarFormulario"
        @saved="cargarFunciones"
      />
      <FuncionesDeleteDialog
        v-if="mostrarEliminar"
        :funcion="funcionSeleccionada"
        @close="cerrarEliminar"
        @deleted="cargarFunciones"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import FuncionesForm from './FuncionesForm.vue';
import FuncionesDeleteDialog from './FuncionesDeleteDialog.vue';
import funcionesService from '@/services/funciones';

const funciones = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const funcionSeleccionada = ref(null);
const search = ref('');

const cargarFunciones = async () => {
  const res = await funcionesService.list();
  funciones.value = Array.isArray(res.data.results) ? res.data.results : res.data;
};

const abrirFormulario = (funcion = null) => {
  funcionSeleccionada.value = funcion;
  mostrarFormulario.value = true;
};
const cerrarFormulario = () => {
  mostrarFormulario.value = false;
  funcionSeleccionada.value = null;
};

const abrirEliminar = (funcion) => {
  funcionSeleccionada.value = funcion;
  mostrarEliminar.value = true;
};
const cerrarEliminar = () => {
  mostrarEliminar.value = false;
  funcionSeleccionada.value = null;
};

onMounted(cargarFunciones);

const funcionesFiltradas = computed(() => {
  if (!search.value) return funciones.value;
  const term = search.value.toLowerCase();
  return funciones.value.filter(f =>
    f.nombre && f.nombre.toLowerCase().includes(term)
  );
});
</script>