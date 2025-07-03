<template>
  <div>
    <h2 class="text-xl font-bold mb-4">Docentes</h2>
    <button @click="abrirFormulario()" class="btn btn-primary mb-2">Nuevo Docente</button>
    <table class="table-auto w-full">
      <thead>
        <tr>
          <th>Cédula</th>
          <th>Primer Nombre</th>
          <th>Apellido Paterno</th>
          <th>Correo</th>
          <th>Categoría</th>
          <th>Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="docente in docentes" :key="docente.id">
          <td>{{ docente.cedula }}</td>
          <td>{{ docente.primer_nombre }}</td>
          <td>{{ docente.apellido_paterno }}</td>
          <td>{{ docente.correo_electronico }}</td>
          <td>{{ docente.categoria }}</td>
          <td>
            <!-- Acciones -->
          </td>
        </tr>
      </tbody>
    </table>
    <DocentesForm v-if="mostrarFormulario" :docente="docenteSeleccionado" @close="cerrarFormulario" @saved="cargarDocentes" />
    <DocentesDeleteDialog v-if="mostrarEliminar" :docente="docenteSeleccionado" @close="cerrarEliminar" @deleted="cargarDocentes" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import DocentesForm from './DocentesForm.vue';
import docenteService from '@/services/docentes';

const docentes = ref([]);
const mostrarFormulario = ref(false);
const docenteSeleccionado = ref(null);

const cargarDocentes = async () => {
  try {
    const res = await docenteService.list();
    // Si tu backend devuelve { results: [...] }
    docentes.value = Array.isArray(res.data.results) ? res.data.results : [];
  } catch (e) {
    docentes.value = [];
  }
};

onMounted(cargarDocentes);

// Llama a cargarDocentes después de crear/editar/eliminar
</script>