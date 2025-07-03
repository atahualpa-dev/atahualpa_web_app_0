<template>
  <div>
    <h2 class="text-xl font-bold mb-4">Estudiantes</h2>
    <button @click="abrirFormulario()" class="btn btn-primary mb-2">Nuevo Estudiante</button>
    <table class="table-auto w-full">
      <thead>
        <tr>
          <th>Cédula</th>
          <th>Primer Nombre</th>
          <th>Apellido Paterno</th>
          <th>Correo</th>
          <th>Teléfono</th>
          <th>Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="estudiante in estudiantes" :key="estudiante.id">
          <td>{{ estudiante.cedula }}</td>
          <td>{{ estudiante.primer_nombre }}</td>
          <td>{{ estudiante.apellido_patemo }}</td>
          <td>{{ estudiante.correo_electronico }}</td>
          <td>{{ estudiante.telefono }}</td>
          <td>
            <button @click="abrirFormulario(estudiante)" class="btn btn-sm">Editar</button>
            <button @click="abrirEliminar(estudiante)" class="btn btn-sm btn-danger">Eliminar</button>
          </td>
        </tr>
      </tbody>
    </table>
    <EstudiantesForm v-if="mostrarFormulario" :estudiante="estudianteSeleccionado" @close="cerrarFormulario" @saved="cargarEstudiantes" />
    <EstudiantesDeleteDialog v-if="mostrarEliminar" :estudiante="estudianteSeleccionado" @close="cerrarEliminar" @deleted="cargarEstudiantes" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import EstudiantesForm from './EstudiantesForm.vue';
import EstudiantesDeleteDialog from './EstudiantesDeleteDialog.vue';
import estudianteService from '@/services/estudiantes';

const estudiantes = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const estudianteSeleccionado = ref(null);

const cargarEstudiantes = async () => {
  const res = await estudianteService.list();
  estudiantes.value = res.data;
};

const abrirFormulario = (estudiante = null) => {
  estudianteSeleccionado.value = estudiante;
  mostrarFormulario.value = true;
};
const cerrarFormulario = () => {
  mostrarFormulario.value = false;
  estudianteSeleccionado.value = null;
};

const abrirEliminar = (estudiante) => {
  estudianteSeleccionado.value = estudiante;
  mostrarEliminar.value = true;
};
const cerrarEliminar = () => {
  mostrarEliminar.value = false;
  estudianteSeleccionado.value = null;
};

onMounted(cargarEstudiantes);
</script>