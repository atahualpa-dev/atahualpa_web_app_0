<template>
    <div class="w-full h-full mx-auto p-0 m-0 justify-center">
        <div>
            <SideBarView />
        </div>
        <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
            <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Gestión de la carga horaria docente
            </h2>
            <section class="w-full mt-6 bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
                <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Controles disponibles</p>
                <div class="flex flex-wrap mt-3 md:mt-6 justify-center md:justify-start gap-x-2 gap-y-3  md:gap-4">
                    <button class="base-button py-1 px-3 bg-blue-600 text-white text-sm"  :disabled="!currentPeriodoLectivo" @click="newHorario">Nueva carga horaria</button>
                    <button class="base-button py-1 px-3 bg-emerald-600 hover:bg-emerald-700 text-white text-sm" :disabled="!currentPeriodoLectivo">Guardar cambios</button>
                    <button class="base-button py-1 px-3 bg-red-600 hover:bg-red-700 text-white text-sm"  :disabled="!currentPeriodoLectivo">Eliminar carga horaria actual</button>
                </div>
                <p class="mt-3 text-red-500 text-xs font-medium" v-if="mensaje">{{ mensaje }}</p>
            </section>

            <section class="mt-6 w-full bg-white px-6 py-5 rounded-xl shadow-xl border border-gray-200">
                <p class="text-lg font-semibold text-gray-800 border-b-2 border-amber-400 pb-1 mb-4">Distributivo docente</p>
                <div v-if="horarioData && currentPeriodoLectivo" class="w-full overflow-x-auto">
                    <TablaCargaHoraria 
                    :data="horarioData"
                    :periodo-lectivo="currentPeriodoLectivo">
                    </TablaCargaHoraria>
                </div>
            </section>
        </main>
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import periodoLectivoService from '../services/periodoLectivoService';
import horarioService from '../services/horariosService';
import {ref, onMounted} from 'vue';
import TablaCargaHoraria from '../components/TablaCargaHoraria.vue';

const currentPeriodoLectivo = ref(null);
const mensaje = ref('');
const mode = ref('new'); //new o update
const horarioData = ref(null);

onMounted(async () =>{
    currentPeriodoLectivo.value = await periodoLectivoService.getCurrentPeriodoLectivo();
    if(!currentPeriodoLectivo.value){
        mensaje.value = 'No hay un periodo lectivo activo';
    }
    const existsHorario = await horarioService.existsHorarioDistributivo();
    if(existsHorario){
        mode.value = 'update';
    }
})

const newHorario = async () =>{
    horarioData.value = await horarioService.generateNewHorario();
}

</script>

<style scoped>
</style>