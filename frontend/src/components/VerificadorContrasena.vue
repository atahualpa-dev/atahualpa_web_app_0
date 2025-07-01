<template>
    <div class="bg-blanco rounded-lg shadow-lg p-6 max-w-xs w-full">
        <h4 class="font-semibold mb-2">Ingrese su contraseña y presione Enter para confirmar la acción</h4>
        <form @submit.prevent >
            <input type="password" class="base-input w-full mt-2">
        </form>
    </div>
</template>
<script setup>
import { useUserStore } from '../stores/userStore';
const userStore = useUserStore();
const emit = defineEmits(['authentication_result']);

</script>
<style scoped>

</style>