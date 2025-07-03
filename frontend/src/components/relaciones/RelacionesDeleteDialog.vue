<template>
  <div class="modal">
    <p>¿Seguro que deseas eliminar la relación "{{ relacion.nombre }}"?</p>
    <button @click="eliminar" class="btn btn-danger">Eliminar</button>
    <button @click="$emit('close')" class="btn">Cancelar</button>
  </div>
</template>

<script setup>
import relacionesService from '@/services/relaciones';
const props = defineProps({ relacion: Object });
const emit = defineEmits(['close', 'deleted']);

const eliminar = async () => {
  await relacionesService.delete(props.relacion.id);
  emit('deleted');
  emit('close');
};
</script>