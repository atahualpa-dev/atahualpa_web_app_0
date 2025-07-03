<template>
  <div class="modal">
    <p>¿Seguro que deseas eliminar la función "{{ funcion.nombre }}"?</p>
    <button @click="eliminar" class="btn btn-danger">Eliminar</button>
    <button @click="$emit('close')" class="btn">Cancelar</button>
  </div>
</template>

<script setup>
import funcionesService from '@/services/funciones';
const props = defineProps({ funcion: Object });
const emit = defineEmits(['close', 'deleted']);

const eliminar = async () => {
  await funcionesService.delete(props.funcion.id);
  emit('deleted');
  emit('close');
};
</script>