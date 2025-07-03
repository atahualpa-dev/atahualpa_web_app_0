<template>
  <div class="modal">
    <p>¿Seguro que deseas eliminar a {{ docente.primer_nombre }} {{ docente.apellido_patemo }}?</p>
    <button @click="eliminar" class="btn btn-danger">Eliminar</button>
    <button @click="$emit('close')" class="btn">Cancelar</button>
  </div>
</template>

<script setup>
import docenteService from '@/services/docentes';
const props = defineProps({ docente: Object });
const emit = defineEmits(['close', 'deleted']);

const eliminar = async () => {
  await docenteService.delete(props.docente.id);
  emit('deleted');
  emit('close');
};
</script>