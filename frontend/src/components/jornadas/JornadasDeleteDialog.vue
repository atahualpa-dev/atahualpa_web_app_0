<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg p-6 w-full max-w-md">
      <h3 class="text-lg font-semibold mb-4">¿Eliminar jornada?</h3>
      <p class="mb-4">¿Estás seguro de que deseas eliminar la jornada <b>{{ jornada?.nombre }}</b>?</p>
      <div class="flex justify-end gap-2">
        <button @click="$emit('close')" class="px-4 py-2 bg-gray-300 rounded">Cancelar</button>
        <button @click="eliminar" class="px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700">Eliminar</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import jornadaService from '@/services/jornadaService';
const props = defineProps({
  jornada: {
    type: Object,
    required: true
  }
});
const emit = defineEmits(['close', 'deleted']);

const eliminar = async () => {
  await jornadaService.deleteJornada(props.jornada.id);
  emit('deleted');
  emit('close');
};
</script>
