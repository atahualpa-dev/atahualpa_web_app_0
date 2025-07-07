<template>
    <div class="bg-white rounded-lg shadow-lg p-6 max-w-xs w-full">
        <h4 class="font-semibold mb-2">{{ props.message }}</h4>
        <div class="flex flex-wrap gap-4 md:gap-5 mt-2 w-full justify-end">
            <button class="text-red-600 font-medium rounded" @click="emit('response', true)">Si</button>
            <button class="text-gray-600 font-medium rounded" @click="emit('response', false)">No</button>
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
