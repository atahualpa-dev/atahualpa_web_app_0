<template>
  <div>
    <h2 class="text-xl font-bold mb-4">Representantes</h2>
    <button @click="abrirFormulario()" class="btn btn-primary mb-2">Nuevo Representante</button>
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
        <tr v-for="representante in representantes" :key="representante.id">
          <td>{{ representante.cedula }}</td>
          <td>{{ representante.primer_nombre }}</td>
          <td>{{ representante.apellido_patemo }}</td>
          <td>{{ representante.correo_electronico }}</td>
          <td>{{ representante.telefono }}</td>
          <td>
            <button @click="abrirFormulario(representante)" class="btn btn-sm">Editar</button>
            <button @click="abrirEliminar(representante)" class="btn btn-sm btn-danger">Eliminar</button>
          </td>
        </tr>
      </tbody>
    </table>
    <RepresentantesForm v-if="mostrarFormulario" :representante="representanteSeleccionado" @close="cerrarFormulario" @saved="cargarRepresentantes" />
    <RepresentantesDeleteDialog v-if="mostrarEliminar" :representante="representanteSeleccionado" @close="cerrarEliminar" @deleted="cargarRepresentantes" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import RepresentantesForm from './RepresentantesForm.vue';
import RepresentantesDeleteDialog from './RepresentantesDeleteDialog.vue';
import representantesService from '@/services/representantes';

const representantes = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const representanteSeleccionado = ref(null);

const cargarRepresentantes = async () => {
  const res = await representantesService.list();
  representantes.value = res.data;
};

const abrirFormulario = (representante = null) => {
  representanteSeleccionado.value = representante;
  mostrarFormulario.value = true;
};
const cerrarFormulario = () => {
  mostrarFormulario.value = false;
  representanteSeleccionado.value = null;
};

const abrirEliminar = (representante) => {
  representanteSeleccionado.value = representante;
  mostrarEliminar.value = true;
};
const cerrarEliminar = () => {
  mostrarEliminar.value = false;
  representanteSeleccionado.value = null;
};

onMounted(cargarRepresentantes);
</script>