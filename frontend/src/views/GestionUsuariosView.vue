<template>
    <div class="w-full h-full mx-auto m-0 p-0 justify-center">
        <div class="fixed inset-0 bg-black opacity-50 z-20"
            @click="formularioActivo = false" 
            v-if="formularioActivo">
        </div> <!--Overlay-->
        <div id="formulario-usuario" class="fixed z-30 bg-white border rounded-lg 
                shadow-lg p-4 w-full max-w-md top-1/3 text-sm
                left-1/2 transform -translate-x-1/2 -translate-y-1/3" v-if="formularioActivo">
            
            <form class="mt-3 base-flex-col items-start gap-3">
                <h3 class="base-h3">Datos de usuario:</h3>
                <div class="flex flex-wrap items-center gap-2">
                    <label class="info-text text-sm ml-3 obligatorio">Username: </label>
                    <input type="text" class="base-p base-input px-3 py-1">
                </div>
                <div class="flex flex-wrap items-center gap-2">
                    <label class="info-text text-sm ml-3 obligatorio">Constraseña: </label>
                    <input type="password" class="base-p base-input px-3 py-1">
                </div>
                <div class="flex flex-wrap items-center gap-2">
                    <label class="info-text text-sm ml-3 obligatorio">Nombre: </label>
                    <input type="text" class="base-p base-input px-3 py-1">
                </div>
                <div class="flex flex-wrap items-center gap-2">
                    <label class="info-text text-sm ml-3">Apellido: </label>
                    <input type="text" class="base-p base-input px-3 py-1">
                </div>
                <div class="flex flex-wrap items-center gap-2">
                    <label class="info-text text-sm ml-3 obligatorio">Correo electrónico: </label>
                    <input type="email" class="base-p base-input px-3 py-1">
                </div>
                <hr>
                <!--Selector de múltiples roles-->
                <h3 class="base-h3 text-center">Roles:</h3>
                <div class="flex flex-wrap items-center gap-2 ml-3">
                    <label class="info-text text-sm font-medium">Seleccione uno o más roles: </label>
                    <select class="base-p base-input px-3 py-1" v-model="selectedGroups">
                        <option v-for="group in groups" :key="group.id" :value="group.id">
                            {{ group.name }}
                        </option>
                    </select>
                </div>
                <div id="grupos-seleccionados" class="bg-blanco mt-3 p-2 w-100" v-if="selectedGroups.length > 0">
                    
                </div>
            </form>
        </div>

        <div>
            <SideBarView/>
        </div>

        <div id="content" class="md:fixed inset-0 md:ml-[35%] lg:ml-[20%] p-4">
            <section class="base-flex-col items-center md:mt-2 xl:mt-4 px-5 text-sm">
                <h2 class="base-h2 text-center capitalize p-1 md:p-2
                bg-blanco mx-auto w-4/5 lg:w-3/5 rounded-md border-4 border-b-azul-oscuro">Usuarios y accesos al
                    sistema</h2>
                <div class="w-full mt-5 flex flex-wrap justify-center gap-3 lg:gap-5">
                    <input class="md:w-2/5 base-input border-2 border-gray-400" maxlength="150" type="text"
                        placeholder="Buscar usuarios..." />
                    <button class="base-button hover:scale-100" @click="formularioActivo = true">Nuevo usuario</button>
                </div>

                <div id="listado-usuarios w-full h-full fixed overflow-y-auto"></div>
            </section>
        </div>
    </div>
</template>
<script setup>
import SideBarView from '../components/SideBarView.vue';
import { useUserStore } from '../stores/userStore.js';
import { ref, onMounted, watch } from 'vue';
import api from '../axios.js';
const userStore = useUserStore();
const formularioActivo = ref(false);
const groups = ref([]);
const selectedGroups = ref([]);

onMounted(async () => {
    try {
        const response = await api.get('usuarios/groups')
        if (response.data) {
            groups.value = response.data
        }
    } catch (error) {
        console.error('Error al cargar los grupos:', error)
    }
})

</script>

<style scoped>
.obligatorio {
    @apply after:content-['*'] after:text-red-600;
}
</style>