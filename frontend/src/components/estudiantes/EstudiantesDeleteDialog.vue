<template>
  <div class="modal">
    <p>¿Seguro que deseas eliminar a {{ estudiante.primer_nombre }} {{ estudiante.apellido_patemo }}?</p>
    <button @click="eliminar" class="btn btn-danger">Eliminar</button>
    <button @click="$emit('close')" class="btn">Cancelar</button>
  </div>
</template>

<script setup>
import estudianteService from '@/services/estudiantes';
const props = defineProps({ estudiante: Object });
const emit = defineEmits(['close', 'deleted']);

const eliminar = async () => {
  await estudianteService.delete(props.estudiante.id);
  emit('deleted');
  emit('close');
};
</script>