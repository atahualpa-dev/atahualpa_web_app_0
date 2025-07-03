<template>
  <div>
    <h2 class="text-xl font-bold mb-4">Funciones</h2>
    <button @click="abrirFormulario()" class="btn btn-primary mb-2">Nueva Función</button>
    <table class="table-auto w-full">
      <thead>
        <tr>
          <th>Nombre</th>
          <th>Activo</th>
          <th>Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="funcion in funciones" :key="funcion.id">
          <td>{{ funcion.nombre }}</td>
          <td>
            <span v-if="funcion.activo">Sí</span>
            <span v-else>No</span>
          </td>
          <td>
            <button @click="abrirFormulario(funcion)" class="btn btn-sm">Editar</button>
            <button @click="abrirEliminar(funcion)" class="btn btn-sm btn-danger">Eliminar</button>
          </td>
        </tr>
      </tbody>
    </table>
    <FuncionesForm v-if="mostrarFormulario" :funcion="funcionSeleccionada" @close="cerrarFormulario" @saved="cargarFunciones" />
    <FuncionesDeleteDialog v-if="mostrarEliminar" :funcion="funcionSeleccionada" @close="cerrarEliminar" @deleted="cargarFunciones" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import FuncionesForm from './FuncionesForm.vue';
import FuncionesDeleteDialog from './FuncionesDeleteDialog.vue';
import funcionesService from '@/services/funciones';

const funciones = ref([]);
const mostrarFormulario = ref(false);
const mostrarEliminar = ref(false);
const funcionSeleccionada = ref(null);

const cargarFunciones = async () => {
  const res = await funcionesService.list();
  funciones.value = res.data;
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
</script>