<template>
  <section
    class="relative border-2 border-gray-300 bg-gray-100 rounded-lg shadow-lg p-4 overflow-y-auto overflow-x-hidden"
  >
    <form id="buscador">
      <button
        class="absolute top-0 right-2 text-gray-500 text-3xl hover:text-gray-700"
        @click.prevent="selectRepresentante(null)"
      >
        &times;
      </button>
      <input
        class="bg-white border-2 w-full text-sm p-1 outline-none focus:ring-2 rounded-lg mt-3 text-gray-600 focus:ring-amber-400"
        type="text"
        placeholder="Buscar representantes..."
        v-model="search"
      />
    </form>

    <div id="lista-representantes" class="h-[10vh] lg:h-[20vh]">
      <p
        v-if="representantes.length === 0"
        class="text-sm text-center text-red-500 font-medium mt-2"
      >
        No se encontraron representantes
      </p>
      <ul v-else class="px-2 mt-2">
        <li
          v-for="representante in representantes"
          :key="representante.id"
          class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          @click="selectRepresentante(representante)"
        >
          {{ representante.primer_nombre }} {{ representante.apellido_paterno }}
          <span v-if="representante.cedula" class="text-xs text-sky-600">({{ representante.cedula }})</span>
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
          :disabled="currentPage >= totalPages || representantes.length === 0"
          @click.prevent="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || representantes.length === 0 }"
        >
          <img :src="nextArrowIcon" alt="next page" class="w-8 h-8 hover:scale-110" />
        </button>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import representantesService from '../../services/representantes';
import backArrowIcon from '../../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../../assets/icons/next-arrow-icon.ico';

const representantes = ref([]);
const totalPages = ref(0);
const currentPage = ref(1);
const search = ref('');

const emit = defineEmits(['selectedRepresentante']);

const props = defineProps({
  extraFilters: {
    type: Object,
    default: null,
    required: false,
  },
})

onMounted(() => {
  loadRepresentantes(1);
});

let debouncerTimer = null;
watch(search, async (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await loadRepresentantes(1, newSearch);
  }, 900);
});

const loadRepresentantes = async (page, query = null) => {
  const result = await representantesService.getRepresentantes(page, search.value, props.extraFilters);
  representantes.value = result.representantes;
  totalPages.value = result.totalPages;
  currentPage.value = page;

  if (!result.success) {
    totalPages.value = 0;
    representantes.value = [];
    currentPage.value = 1;
    return;
  }

  document.getElementById("buscador")?.scrollIntoView({ behavior: 'smooth', block: 'start' });
};

const selectRepresentante = (representante) => {
  emit('selectedRepresentante', representante);
};

function nextPage() {
  if (currentPage.value < totalPages.value) loadRepresentantes(currentPage.value + 1);
}

function prevPage() {
  if (currentPage.value > 1) loadRepresentantes(currentPage.value - 1);
}
</script>

<style scoped></style>