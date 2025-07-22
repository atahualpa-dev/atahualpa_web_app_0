<template>
  <!-- Modal de confirmación para eliminar una relación laboral -->
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-40 z-50">
    <div class="bg-white rounded-lg shadow-lg max-w-sm w-full p-6 relative">
      <!-- Botón cerrar (esquina superior derecha) -->
      <button
        class="absolute top-3 right-3 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <div class="mb-4">
        <h3 class="text-lg font-bold text-gray-800 mb-2">Eliminar Relación Laboral</h3>
        <p class="text-gray-700">
          ¿Seguro que deseas eliminar la relación
          <span class="font-semibold text-red-600">
            "{{ relacion.nombre }}"
          </span>
          ?
        </p>
      </div>
      <!-- Mensaje de error de la API -->
      <div v-if="errorApi" class="text-xs text-red-600 mb-2">{{ errorApi }}</div>
      <!-- Botones de acción -->
      <div class="flex justify-end gap-2 mt-6">
        <button
          @click="$emit('close')"
          class="px-4 py-2 bg-gray-200 text-gray-800 rounded hover:bg-gray-300 transition focus:outline focus:ring-2 focus:ring-gray-400"
          :disabled="loading"
        >
          Cancelar
        </button>
        <button
          @click="eliminar"
          class="px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700 transition focus:outline focus:ring-2 focus:ring-red-400 flex items-center gap-2"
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
// Importaciones de Vue y servicio de relaciones
import { ref } from 'vue';
import relacionesService from '@/services/relaciones';
const props = defineProps({ relacion: Object });
const emit = defineEmits(['close', 'deleted']);
const loading = ref(false); // Estado de carga
const errorApi = ref(''); // Error de la API

// Lógica para eliminar la relación laboral
const eliminar = async () => {
  loading.value = true;
  errorApi.value = '';
  try {
    await relacionesService.delete(props.relacion.id); // Llama a la API para eliminar
    emit('deleted'); // Notifica a la lista para recargar
    emit('close'); // Cierra el diálogo
  } catch (e) {
    errorApi.value = e?.message || 'Error al eliminar. Intenta nuevamente.';
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.loader {
  border: 2px solid #f3f3f3;
  border-top: 2px solid #e3342f;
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