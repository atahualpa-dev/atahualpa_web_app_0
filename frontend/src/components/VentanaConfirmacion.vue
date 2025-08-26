<template>
    <div class="bg-white rounded-lg shadow-lg p-6 w-full max-w-md mx-auto">
        <div class="flex flex-col items-center">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500 mb-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
            <h3 class="text-lg font-semibold text-gray-800 mb-2">Confirmar acción</h3>
            <p class="text-gray-600 mb-6">{{ message }}</p>
            <div class="flex gap-4 justify-center w-full">
                <button @click="$emit('response', true)"
                    class="bg-red-500 hover:bg-red-600 text-white px-4 py-2 text-base border border-red-600 focus:outline focus:ring-2 focus:ring-red-400"
                    style="border-radius: 0.25rem; min-width: 2.5rem; min-height: 2.5rem; display: flex; align-items: center; justify-content: center;"
                >Eliminar</button>
                <button @click="$emit('response', false)"
                    class="bg-gray-300 hover:bg-gray-400 text-gray-800 px-4 py-2 rounded focus:outline focus:ring-2 focus:ring-gray-400"
                >Cancelar</button>
            </div>
        </div>
    </div>
</template>
<script setup>
const props = defineProps({
    message: {
        type: String,
        required: true
    }
});
const emit = defineEmits(['response']);
</script>

<style scoped>
</style>
