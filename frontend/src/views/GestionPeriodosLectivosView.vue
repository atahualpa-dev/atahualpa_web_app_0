<template>
    <div class="w-full h-full mx-auto p-0 m-0 justify-center">
        <div>
            <SideBarView />
        </div>
        <div v-if="visibleForm" 
            id="formulario-periodo-lectivo"
            class="absolute inset-0 z-40 bg-black bg-opacity-50 flex items-center justify-center">
            <FormularioPeriodoLectivo 
                :mode="mode" 
                :visibleForm="visibleForm"
                @closeForm="visibleForm = false"
                >
            </FormularioPeriodoLectivo>
        </div>
        <main id="content"
            class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
            <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Registro de periodos lectivos
            </h2>
            <section id="search-create-controls" class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">  
                <div class="flex flex-col gap-1 items-start justify-center w-full sm:w-2/5 ">
                    <input class="base-input w-full border-2 border-gray-400" 
                    maxlength="150" 
                    type="text"
                    placeholder="Buscar periodos" />
                    <div class="flex flex-wrap gap-2 mt-1 items-center">
                        <span class="text-sm text-gray-600 font-semibold">Filtros: </span>
                        <button class="text-xs bg-gray-500 text-white p-1 rounded hover:bg-gray-600">Año</button>
                        <button class="text-xs bg-gray-500 text-white p-1 rounded hover:bg-gray-600">Nombre</button>
                    </div>
                </div>
                <button class="base-button py-2 text-sm px-3 hover:scale-100" 
                    @click="abrirFormularioNuevoUsuario">
                    + Nuevo periodo
                </button>
            </section>
        </main>
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import FormularioPeriodoLectivo from '../components/formularios/FormularioPeriodoLectivo.vue';
import {ref,onMounted} from 'vue';

const visibleForm = ref(false);
const mode = ref('create');

const abrirFormularioNuevoUsuario = () => {
    visibleForm.value = true;
    mode.value = 'create';
}

</script>

<style scoped></style>