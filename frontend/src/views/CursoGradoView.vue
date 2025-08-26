<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center bg-white-200">
    <div class="md:fixed w-full" :class="currentView === 'grados'? 'z-30': 'z-50'">
      <SideBarView />
    </div>

    <div
      id="content"
      class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center gap-5 z-10"
    >
      <nav class="bg-white w-full max-w-5xl rounded-xl shadow-md border border-gray-200">
        <ul class="flex gap-4 px-4 py-2">
          <li>
            <button
              :class="[
                'px-4 py-2 text-sm border-2 border-b-4 rounded-md font-medium transition-all duration-200',
                currentView === 'cursos'
                  ? ' border-b-amber-400 shadow-md'
                  : 'text-gray-700 hover:border-amber-400'
              ]"
              @click="currentView = 'cursos'"
            >
              Cursos
            </button>
          </li>
          <li>
            <button
              :class="[
                'px-4 py-2 text-sm border-2 border-b-4 rounded-md font-medium transition-all duration-200',
                currentView === 'grados'
                  ? ' border-b-amber-400 shadow-md'
                  : 'text-gray-700 hover:border-amber-400'
              ]"
              @click="currentView = 'grados'"
            >
              Paralelos
            </button>
          </li>
        </ul>
      </nav>

      <!-- Mensaje de periodo académico inactivo -->
      <div v-if="!periodoLectivoActivo" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center">
        <div class="flex justify-center mb-4">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
          </svg>
        </div>
        <h3 class="text-xl font-semibold text-gray-800 mb-2">Período Académico Inactivo</h3>
        <p class="text-gray-600 mb-4">No es posible gestionar cursos o paralelos hasta que exista un período académico activo.</p>
      </div>

      <section class="w-full" v-if="periodoLectivoActivo">
        <CursosView v-if="currentView === 'cursos'" />
        <GradosView v-if="currentView === 'grados'" />
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import CursosView from './CursosView.vue';
import GradosView from './GradosView.vue';
import periodoLectivoService from '../services/periodoLectivoService';

const currentView = ref('cursos');
const periodoLectivoActivo = ref(true);

onMounted(async () => {
  const periodoLectivo = await periodoLectivoService.getCurrentPeriodoLectivo();
  periodoLectivoActivo.value = periodoLectivo !== null;
});
</script>

<style scoped>
</style>
