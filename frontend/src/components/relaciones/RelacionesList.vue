<template>
  <div class="p-6 bg-gray-100 min-h-screen">
    <div class="bg-white rounded-lg shadow p-6">
      <!-- Encabezado estilo tarjeta -->
      <h2 class="base-h2 text-lg md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-blue-700">Relaciones Laborales</h2>
      <!-- Barra de búsqueda y botón -->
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
          + Nueva Relación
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
            v-for="relacion in relacionesFiltradas"
            :key="relacion.id"
            class="border-b hover:bg-gray-100 transition"
          >
            <td class="px-4 py-2">{{ relacion.nombre }}</td>
            <td class="px-4 py-2">
              <span
                :class="relacion.activo ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'"
                class="px-2 py-1 rounded text-xs font-semibold"
              >
                {{ relacion.activo ? 'Sí' : 'No' }}
              </span>
            </td>
            <td class="px-4 py-2 flex gap-2">
              <button
                @click="abrirFormulario(relacion)"
                class="p-2 rounded bg-yellow-300 hover:bg-yellow-400 transition"
                title="Editar"
              >
                <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.232 5.232l3.536 3.536M9 13l6-6m2 2l-6 6m-2 2h2v2H7v-2h2z" />
                </svg>
              </button>
              <button
                @click="abrirEliminar(relacion)"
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
      <RelacionesForm
        v-if="mostrarFormulario"
        :relacion="relacionSeleccionada"
        @close="cerrarFormulario"
        @saved="cargarRelaciones"
      />
      <RelacionesDeleteDialog
        v-if="mostrarEliminar"
        :relacion="relacionSeleccionada"
        @close="cerrarEliminar"
        @deleted="cargarRelaciones"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import RelacionesForm from './RelacionesForm.vue';
import RelacionesDeleteDialog from './RelacionesDeleteDialog.vue';
import relacionesService from '@/services/relaciones';

const relaciones = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const relacionSeleccionada = ref(null);
const search = ref('');

const cargarRelaciones = async () => {
  const res = await relacionesService.list();
  relaciones.value = Array.isArray(res.data.results) ? res.data.results : [];
};

const abrirFormulario = (relacion = null) => {
  relacionSeleccionada.value = relacion;
  mostrarFormulario.value = true;
};
const cerrarFormulario = () => {
  mostrarFormulario.value = false;
  relacionSeleccionada.value = null;
};

const abrirEliminar = (relacion) => {
  relacionSeleccionada.value = relacion;
  mostrarEliminar.value = true;
};
const cerrarEliminar = () => {
  mostrarEliminar.value = false;
  relacionSeleccionada.value = null;
};

onMounted(cargarRelaciones);

const relacionesFiltradas = computed(() => {
  if (!search.value) return relaciones.value;
  const term = search.value.toLowerCase();
  return relaciones.value.filter(r =>
    r.nombre && r.nombre.toLowerCase().includes(term)
  );
});
</script>