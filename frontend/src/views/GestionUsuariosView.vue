<template>
    <div class="w-full h-full mx-auto m-0 p-0 justify-center">
        <div v-show="notificacionActiva" id="notificacion" 
            class=" bg-white z-40 px-4 py-3 absolute right-3 top-3 border-l-4 border-l-amber-500
                text-sm text-gray-800 shadow-lg rounded-md transition-all duration-200 ease-in-out">
            <p>{{ mensajeNotificacion }}</p>
            <button class="mt-1 bg-amber-100 px-2 py-1 rounded text-amber-600 hover:text-amber-700 focus:outline-none"
                @click="notificacionActiva = false">
                Ok
            </button>
        </div>
        <div class="fixed inset-0 bg-black opacity-50 z-20" @click="closeForm" v-if="formularioActivo"></div> <!--Overlay-->

        <div id="formulario-usuario"
            class="fixed inset-0 z-30 bg-black bg-opacity-50 flex items-center justify-center p-4"
            v-if="formularioActivo">
            <FormularioUsuario 
                :formularioActivo="formularioActivo" 
                @closeForm="formularioActivo = false" 
                :mode="mode"
                @formResult="showNotification"></FormularioUsuario>
        </div>

        <div>
            <SideBarView />
        </div>

        <div id="content" class="md:fixed inset-0 md:ml-[35%] lg:ml-[20%] p-4">
            <section class="base-flex-col items-center md:mt-2 xl:mt-4 px-5 text-sm">
                <h2 class="base-h2 text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 lg:w-3/5 rounded-md border-4 border-b-azul-oscuro">Usuarios y accesos al sistema</h2>
                <div class="w-full mt-5 flex flex-wrap justify-center gap-3 lg:gap-5">
                    <input class="md:w-2/5 base-input border-2 border-gray-400" maxlength="150" type="text"
                        placeholder="Buscar usuarios..." />
                    <button class="base-button hover:scale-100" @click="{formularioActivo = true; mode = 'create'}">Nuevo usuario</button>
                </div>

                <div id="listado-usuarios w-full h-full fixed overflow-y-auto"></div>
            </section>
        </div>
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import { useUserStore } from '../stores/userStore.js';
import { ref } from 'vue';
import FormularioUsuario from '../components/usuarios/FormularioUsuario.vue';
const userStore = useUserStore();
const formularioActivo = ref(false);
const notificacionActiva = ref(false);
const mensajeNotificacion = ref('Mensaje de prueba aaaaaaa');
const mode = ref('create');

function showNotification(result){
    notificacionActiva.value = true;
    mensajeNotificacion.value = result.message;
    setTimeout(() => {
        notificacionActiva.value = false;
    }, 5000);
}

</script>
