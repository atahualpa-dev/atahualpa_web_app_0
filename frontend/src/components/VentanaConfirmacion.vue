<template>
    <div class="bg-white rounded-lg shadow-lg p-6 w-full max-w-md mx-auto">
        <div class="flex flex-col items-center">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500 mb-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
            <h3 class="text-lg font-semibold text-gray-800 mb-2">Confirmar acción</h3>
            <p class="text-gray-600 mb-6">{{ message }}</p>
            <div class="flex gap-4 justify-center w-full">
                <button
        class="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded"
        @click="$emit('response', true)"
      >
        {{ confirmText || 'Confirmar' }}
      </button>
      <button
        class="bg-gray-300 hover:bg-gray-400 text-gray-800 px-4 py-2 rounded"
        @click="$emit('response', false)"
      >
        {{ cancelText || 'Cancelar' }}
      </button>
            </div>
        </div>
    </div>
</template>
<script setup>
defineProps({
  message: String,
  confirmText: String,
  cancelText: String,
});
</script>

<style scoped>
</style>
