<template>
  <div>
    <h2 class="text-xl font-bold mb-4">Relaciones</h2>
    <button @click="abrirFormulario()" class="btn btn-primary mb-2">Nueva Relación</button>
    <table class="table-auto w-full">
      <thead>
        <tr>
          <th>Nombre</th>
          <th>Activo</th>
          <th>Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="relacion in relaciones" :key="relacion.id">
          <td>{{ relacion.nombre }}</td>
          <td>
            <span v-if="relacion.activo">Sí</span>
            <span v-else>No</span>
          </td>
          <td>
            <button @click="abrirFormulario(relacion)" class="btn btn-sm">Editar</button>
            <button @click="abrirEliminar(relacion)" class="btn btn-sm btn-danger">Eliminar</button>
          </td>
        </tr>
      </tbody>
    </table>
    <RelacionesForm v-if="mostrarFormulario" :relacion="relacionSeleccionada" @close="cerrarFormulario" @saved="cargarRelaciones" />
    <RelacionesDeleteDialog v-if="mostrarEliminar" :relacion="relacionSeleccionada" @close="cerrarEliminar" @deleted="cargarRelaciones" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import RelacionesForm from './RelacionesForm.vue';
import RelacionesDeleteDialog from './RelacionesDeleteDialog.vue';
import relacionesService from '@/services/relaciones';

const relaciones = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const relacionSeleccionada = ref(null);

const cargarRelaciones = async () => {
  const res = await relacionesService.list();
  relaciones.value = res.data;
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
</script>