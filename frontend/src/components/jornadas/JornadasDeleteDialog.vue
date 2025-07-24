<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg p-6 w-full max-w-md">
      <h3 class="text-lg font-semibold mb-4">¿Eliminar jornada?</h3>
      <p class="mb-4">¿Estás seguro de que deseas eliminar la jornada <b>{{ jornada?.nombre }}</b>?</p>
      <div v-if="error" class="text-xs text-red-600 mb-2">{{ error }}</div>
      <div class="flex justify-end gap-2 mt-6">
        <button @click="$emit('close')" class="px-4 py-2 bg-gray-300 rounded" :disabled="loading">Cancelar</button>
        <button @click="eliminar" class="px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700 flex items-center gap-2" :disabled="loading">
          <span v-if="loading" class="loader mr-2"></span>
          Eliminar
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import jornadaService from '@/services/jornadaService';
const props = defineProps({
  jornada: {
    type: Object,
    required: true
  }
});
const emit = defineEmits(['close', 'deleted']);

const loading = ref(false);
const error = ref('');

const eliminar = async () => {
  loading.value = true;
  error.value = '';
  try {
    const res = await jornadaService.deleteJornada(props.jornada.id);
    if (!res.success) throw new Error(res.message);
    emit('deleted');
    emit('close');
  } catch (e) {
    error.value = e?.message || 'Ocurrió un error al eliminar la jornada.';
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.loader {
  border: 2px solid #f3f3f3;
  border-top: 2px solid #3498db;
  border-radius: 50%;
  width: 16px;
  height: 16px;
  animation: spin 1s linear infinite;
  display: inline-block;
}
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>
