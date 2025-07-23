<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-40 z-50">
    <div class="bg-white rounded-lg shadow-lg max-w-sm w-full p-6 relative">
      <button
        class="absolute top-3 right-3 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <div class="mb-4">
        <h3 class="text-lg font-bold text-gray-800 mb-2">Eliminar Representante</h3>
        <p class="text-gray-700">
          ¿Seguro que deseas eliminar a
          <span class="font-semibold text-red-600">
            {{ representante.primer_nombre }} {{ representante.apellido_paterno }}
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
import representantesService from '@/services/representantes';
const props = defineProps({ representante: Object });
const emit = defineEmits(['close', 'deleted']);

const loading = ref(false);
const error = ref('');

const eliminar = async () => {
  loading.value = true;
  error.value = '';
  try {
    await representantesService.delete(props.representante.id);
    emit('deleted');
    emit('close');
  } catch (e) {
    error.value = e?.message || 'Ocurrió un error al eliminar el representante.';
  } finally {
    loading.value = false;
  }
};
</script>