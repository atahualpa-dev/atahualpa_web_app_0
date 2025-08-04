<template>
  <section class="relative border-2 border-gray-300 bg-gray-100 rounded-lg shadow-lg p-4 overflow-y-auto overflow-x-hidden">
    <form id="buscador">
      <button class="absolute top-0 right-2 text-gray-500 text-3xl hover:text-gray-700" @click.prevent="selectItem(null)">
        &times;
      </button>
      <input class="bg-white border-2 w-full text-sm p-1 outline-none focus:ring-2 rounded-lg mt-3 text-gray-600 focus:ring-amber-400"
             type="text" placeholder="Buscar docentes..." v-model="search" />
    </form>

    <div id="lista" class="h-[10vh] lg:h-[20vh]">
      <p v-if="docentes.length === 0" class="text-sm text-center text-red-500 font-medium mt-2">No se encontraron docentes</p>
      <ul v-else class="px-2 mt-2">
        <li v-for="docente in docentes" :key="docente.id"
            class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
            @click="selectItem(docente)">
          {{ docente.primer_nombre }} {{ docente.apellido_paterno }} 
          <span class="text-xs text-emerald-700">
            ({{ docente.cedula }})
          </span>
          
        </li>
      </ul>

      <div class="flex justify-start gap-1 mt-1">
        <button class="px-2 py-1 rounded" :disabled="currentPage === 1" @click.prevent="prevPage"
                :class="{ 'cursor-not-allowed': currentPage === 1 }">
          <img :src="backArrowIcon" alt="previous" class="w-8 h-8 hover:scale-105" />
        </button>
        <button class="px-2 py-1 rounded" :disabled="currentPage >= totalPages || docentes.length === 0"
                @click.prevent="nextPage"
                :class="{ 'cursor-not-allowed': currentPage >= totalPages || docentes.length === 0 }">
          <img :src="nextArrowIcon" alt="next" class="w-8 h-8 hover:scale-110" />
        </button>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import docenteService from '../../services/docentes';
import backArrowIcon from '../../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../../assets/icons/next-arrow-icon.ico';

const docentes = ref([]);
const search = ref('');
const totalPages = ref(0);
const currentPage = ref(1);

const emit = defineEmits(['selected-docente']);
const props = defineProps({
  extraFilters: { type: Object, default: null, required: false }
});

const loadData = async (page = 1) => {
  const result = await docenteService.getDocentes(page, search.value, props.extraFilters);
  docentes.value = result.docentes;
  totalPages.value = result.totalPages;
  currentPage.value = page;
  if (!result.success) {
    docentes.value = [];
    totalPages.value = 0;
  }
};

const selectItem = (item) => emit('selected-docente', item);
const nextPage = () => currentPage.value < totalPages.value && loadData(currentPage.value + 1);
const prevPage = () => currentPage.value > 1 && loadData(currentPage.value - 1);

onMounted(() => loadData(1));
let debouncerTimer = null;
watch(search, async (newSearch) => { 
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => { 
    await loadData(1, newSearch);
  }, 900)
});
</script>
