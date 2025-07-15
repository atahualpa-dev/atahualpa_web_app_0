<template>
  <section class="relative border-2 border-gray-300 bg-gray-100 
    rounded-lg shadow-lg p-4 overflow-y-auto overflow-x-hidden">
    <form id="buscador">
      <button class="absolute top-0 right-2 text-gray-500 text-3xl hover:text-gray-700"
        @click.prevent="selectCurso(null)">&times;
    </button>
      <input
        class="bg-white border-2 w-full text-sm p-1 outline-none focus:ring-2 rounded-lg mt-3 text-gray-600 focus:ring-amber-400"
        type="text"
        placeholder="Buscar cursos..."
        v-model="search"/>
    </form>

    <div id="lista-cursos" class="h-[10vh] lg:h-[20vh]">
      <p
        v-if="cursos.length === 0"
        class="text-sm text-center text-red-500 font-medium mt-2">
        No se encontraron cursos
      </p>
      <ul v-else class="px-2 mt-2">
        <li
          v-for="curso in cursos"
          :key="curso.id"
          class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          @click="selectCurso(curso)">
          {{ `${curso.nombre} (${curso.subnivel})` }}
        </li>
      </ul>

      <div class="flex justify-start gap-1 mt-1">
        <button
          class="px-2 py-1 rounded"
          :disabled="currentPage === 1"
          @click.prevent="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 }"
        >
          <img :src="backArrowIcon" alt="previous page" class="w-8 h-8 hover:scale-105" />
        </button>
        <button
          class="px-2 py-1 rounded"
          :disabled="currentPage >= totalPages || cursos.length === 0"
          @click.prevent="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || cursos.length === 0 }"
        >
          <img :src="nextArrowIcon" alt="next page" class="w-8 h-8 hover:scale-110" />
        </button>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import cursoService from '../../services/cursoService';
import backArrowIcon from '../../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../../assets/icons/next-arrow-icon.ico';

const cursos = ref([]);
const totalPages = ref(0);
const currentPage = ref(1);
const search = ref('');

const props = defineProps({
  extraFilters: {
    type: Object,
    default: null,
    required:false,
  },
})

const emit = defineEmits(['selectedCurso']);

onMounted(() => {
  loadCursos(1);
});

watch(search, async (newSearch) => {
  setTimeout(async () => {
    await loadCursos(1, newSearch);
  }, 900);
});

const loadCursos = async (page) => {
  const result = await cursoService.getCursos(page, search.value, props.extraFilters);
  cursos.value = result.cursos;
  totalPages.value = result.totalPages;
  currentPage.value = page;

  if (!result.success) {
    totalPages.value = 0;
    cursos.value = [];
    currentPage.value = 1;
    return;
  }

  document.getElementById("buscador")?.scrollIntoView({ behavior: "smooth", block: "start" });
};

const selectCurso= (curso) => {
  emit('selectedCurso', curso);
}

function nextPage() {
  if (currentPage.value < totalPages.value) loadCursos(currentPage.value + 1);
}

function prevPage() {
  if (currentPage.value > 1) loadCursos(currentPage.value - 1);
}


</script>

<style scoped>
</style>
