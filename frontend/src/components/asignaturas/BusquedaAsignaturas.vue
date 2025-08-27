<template>
  <section
    class="relative border-2 border-gray-300 bg-gray-100 rounded-lg shadow-lg p-4 overflow-y-auto overflow-x-hidden">
    <form id="buscador">
      <button class="absolute top-0 right-2 text-gray-500 text-3xl hover:text-gray-700" @click.prevent="emit('close')">
        &times;
      </button>
      <input
        class="bg-white border-2 w-full text-sm p-1 outline-none focus:ring-2 rounded-lg mt-3 text-gray-600 focus:ring-amber-400"
        type="text" placeholder="Buscar asignaturas..." v-model="search" />
    </form>

    <div id="lista-asignaturas" class="h-[10vh] lg:h-[20vh]">
      <p v-if="asignaturas.length === 0" class="text-sm text-center text-red-500 font-medium mt-2">
        No se encontraron asignaturas
      </p>
      <ul v-else-if="mode === 'single-selection'" class="px-2 mt-2">
        <li v-for="asignatura in asignaturas" :key="asignatura.id"
          class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          @click="selectAsignatura(asignatura)">
          {{ asignatura.nombre }}
          <span v-if="asignatura.es_optativa" class="text-xs text-sky-600">(Optativa)</span>
          <span v-if="asignatura.es_tecnica" class="text-xs text-sky-600">(Técnica)</span>
        </li>
      </ul>

      <div v-else-if="mode === 'multiple-selection'" class="px-2 mt-2">
        <ul>
          <li v-for="asignatura in asignaturas" :key="asignatura.id"
            class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
            @click="console.log(selectedAsignaturasMulti)">
            <input type="checkbox" class="mr-2" :value="asignatura" v-model="selectedAsignaturasMulti">
            {{ asignatura.nombre }}
            <span v-if="asignatura.es_optativa" class="text-xs text-sky-600">(Optativa)</span>
            <span v-if="asignatura.es_tecnica" class="text-xs text-sky-600">(Técnica)</span>
          </li>
        </ul>
        <div class="flex flex-wrap w-full justify-end">
          <button class="text-base bg-emerald-500 text-white hover:bg-emerald-600 font-medium px-3 py-0.5 rounded-lg"
            @click="selectAsignaturasMulti">Ok</button>
        </div>
      </div>
      <div class="flex justify-start gap-1 mt-1">
        <button class="px-2 py-1 rounded" :disabled="currentPage === 1" @click.prevent="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 }">
          <img :src="backArrowIcon" alt="previous page" class="w-8 h-8 hover:scale-105" />
        </button>
        <button class="px-2 py-1 rounded" :disabled="currentPage >= totalPages || asignaturas.length === 0"
          @click.prevent="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || asignaturas.length === 0 }">
          <img :src="nextArrowIcon" alt="next page" class="w-8 h-8 hover:scale-110" />
        </button>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import asignaturaService from '../../services/asignaturaService';
import backArrowIcon from '../../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../../assets/icons/next-arrow-icon.ico';

const asignaturas = ref([]);
const totalPages = ref(0);
const currentPage = ref(1);
const search = ref('');

const emit = defineEmits(['selectedAsignatura', 'selectedAsignaturasMulti', 'close']);
const mode = ref('single-selection');
const selectedAsignaturasMulti = ref([]);

const props = defineProps({
  extraFilters: {
    type: Object,
    default: null,
    required: false,
  },
  mode: {
    type: String,
    default: 'single-selection', //multiple-selection
    required: false,
  },
})

onMounted(() => {
  loadAsignaturas(1);
  if (props.mode) {
    mode.value = props.mode
  }
});

let debouncerTimer = null;
watch(search, async (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await loadAsignaturas(1, newSearch);
  }, 900);
});

const loadAsignaturas = async (page, query = null) => {
  const result = await asignaturaService.getAsignaturas(page, search.value, props.extraFilters);
  asignaturas.value = result.asignaturas;
  totalPages.value = result.totalPages;
  currentPage.value = page;

  if (!result.success) {
    totalPages.value = 0;
    asignaturas.value = [];
    currentPage.value = 1;
    return;
  }

  document.getElementById("buscador")?.scrollIntoView({ behavior: 'smooth', block: 'start' });
};

const selectAsignatura = (asignatura) => {
  if (mode.value === 'single-selection') {
    emit('selectedAsignatura', asignatura);
    emit('close');
  }
};

const selectAsignaturasMulti = () => {
  if (mode.value === 'multiple-selection') {
    emit('selectedAsignaturasMulti', selectedAsignaturasMulti.value);
    emit('close');
  }
}

function nextPage() {
  if (currentPage.value < totalPages.value) loadAsignaturas(currentPage.value + 1);
}

function prevPage() {
  if (currentPage.value > 1) loadAsignaturas(currentPage.value - 1);
}
</script>

<style scoped></style>
