<template>
  <div class="w-full h-full mx-auto m-0 p-0 justify-center">
    <div>
      <SideBarView/>
    </div>

    <div id="content" class="relative md:fixed inset-0 md:ml-[25%] lg:ml-[20%] px-5 lg:px-10 py-2">
      <div class="flex flex-wrap justify-between items-center gap-3">
        <div>
          <h1 class="base-h2 text-2xl md:text-3xl p-2 text-left md:mt-4 xl:mt-5 ">
          ¡Bienvenido <span class="text-azul-oscuro underline">{{ userStore.username }}</span>!
          </h1>
          <p class="p-1 text-gray-600 font-medium">Estamos encantados de tenerte de vuelta</p>
        </div>

        <p class="p-1 text-gray-600 font-semibold text-lg "
        :class="currentPeriodoLectivo ? '': 'text-red-500'">
          {{ currentPeriodoLectivo ? currentPeriodoLectivo.nombre : 'Periodo finalizado/eliminado' }}
        </p>
      </div>
      

      <section id="card" class="relative mt-6 rounded-2xl overflow-hidden shadow-xl min-h-[400px] h-[65vh] bg-gray-200">
        <div 
            class="absolute inset-0"
            :style="{
                backgroundImage: `url(${fondo})`,
                backgroundRepeat: 'no-repeat',
                backgroundSize: 'cover',
                backgroundPosition: 'top'
            }">
        </div>
        <div class="absolute inset-0 bg-gradient-to-b md:bg-gradient-to-t from-black/70 to-black/30 flex items-start md:items-end">
            <div class="flex flex-col items-start justify-center gap-2 p-6 md:p-8 text-white w-full">
                <h2 class="font-semibold text-xl md:text-2xl">Explora las funcionalidades 📖​</h2>
                <p>Comienza a gestionar tus actividades con nuestras herramientas integradas </p>
            </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import imagen from '../assets/fondo.webp';
import SideBarView from '../components/SideBarView.vue';
import { useUserStore } from '../stores/userStore.js';
import periodoLectivoService from '../services/periodoLectivoService.js';
const userStore = useUserStore();
const currentPeriodoLectivo = ref(null);

onMounted(async () =>{
  currentPeriodoLectivo.value = await periodoLectivoService.getCurrentPeriodoLectivo();
})
const fondo = ref(imagen);
</script>
