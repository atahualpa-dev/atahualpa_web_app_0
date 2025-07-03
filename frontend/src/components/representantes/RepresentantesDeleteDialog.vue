<template>
  <div class="modal">
    <p>¿Seguro que deseas eliminar a {{ representante.primer_nombre }} {{ representante.apellido_patemo }}?</p>
    <button @click="eliminar" class="btn btn-danger">Eliminar</button>
    <button @click="$emit('close')" class="btn">Cancelar</button>
  </div>
</template>

<script setup>
import representantesService from '@/services/representantes';
const props = defineProps({ representante: Object });
const emit = defineEmits(['close', 'deleted']);

const eliminar = async () => {
  await representantesService.delete(props.representante.id);
  emit('deleted');
  emit('close');
};
</script>