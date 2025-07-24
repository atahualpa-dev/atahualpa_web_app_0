<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-40 z-50">
    <div class="bg-white rounded-lg shadow-lg max-w-sm w-full p-6 relative">
      <button
        class="absolute top-3 right-3 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <div class="mb-4">
        <h3 class="text-lg font-bold text-gray-800 mb-2">Eliminar Actividad Complementaria</h3>
        <p class="text-gray-700">
          ¿Seguro que deseas eliminar la actividad
          <span class="font-semibold text-red-600">
            {{ actividad.nombre }}
          </span>
          ?
        </p>
      </div>
      <div v-if="error" class="text-xs text-red-600 mb-2">{{ error }}</div>
      <div class="flex justify-end gap-2 mt-6">
        <button
          @click="$emit('close')"
          class="px-4 py-2 bg-gray-200 text-gray-800 rounded hover:bg-gray-300 transition"
          :disabled="loading"
        >
          Cancelar
        </button>
        <button
          @click="eliminar"
          class="px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700 transition flex items-center gap-2"
          :disabled="loading"
        >
          <span v-if="loading" class="loader mr-2"></span>
          Eliminar
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import actividadesService from '@/services/actividades_complementarias';
const props = defineProps({ actividad: Object });
const emit = defineEmits(['close', 'deleted']);

const loading = ref(false);
const error = ref('');

const eliminar = async () => {
  loading.value = true;
  error.value = '';
  try {
    const res = await actividadesService.delete(props.actividad.id);
    if (!res.success) throw new Error(res.message);
    emit('deleted');
    emit('close');
  } catch (e) {
    error.value = e?.message || 'Ocurrió un error al eliminar la actividad.';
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
