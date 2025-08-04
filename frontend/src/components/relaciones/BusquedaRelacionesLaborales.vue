<template>
  <section
    class="relative border-2 border-gray-300 bg-gray-100 rounded-lg shadow-lg p-4 overflow-y-auto overflow-x-hidden"
  >
    <form id="buscador">
      <button
        class="absolute top-0 right-2 text-gray-500 text-3xl hover:text-gray-700"
        @click.prevent="selectRelacion(null)"
      >
        &times;
      </button>
      <input
        class="bg-white border-2 w-full text-sm p-1 outline-none focus:ring-2 rounded-lg mt-3 text-gray-600 focus:ring-amber-400"
        type="text"
        placeholder="Buscar relaciones laborales..."
        v-model="search"
      />
    </form>

    <div id="lista-relaciones" class="h-[10vh] lg:h-[20vh]">
      <p
        v-if="relacionesList.length === 0"
        class="text-sm text-center text-red-500 font-medium mt-2"
      >
        No se encontraron relaciones laborales
      </p>
      <ul v-else class="px-2 mt-2">
        <li
          v-for="relacion in relacionesList"
          :key="relacion.id"
          class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          @click="selectRelacion(relacion)"
        >
          {{ relacion.nombre }}
          <span v-if="relacion.descripcion" class="text-xs text-gray-400">({{ relacion.descripcion }})</span>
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
          :disabled="currentPage >= totalPages || relacionesList.length === 0"
          @click.prevent="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || relacionesList.length === 0 }"
        >
          <img :src="nextArrowIcon" alt="next page" class="w-8 h-8 hover:scale-110" />
        </button>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import relaciones from '../../services/relaciones';
import backArrowIcon from '../../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../../assets/icons/next-arrow-icon.ico';

const relacionesList = ref([]);
const totalPages = ref(0);
const currentPage = ref(1);
const search = ref('');

const emit = defineEmits(['selectedRelacion']);

const props = defineProps({
  extraFilters: {
    type: Object,
    default: null,
    required: false,
  },
});

onMounted(() => {
  loadRelaciones(1);
});

let debouncerTimer = null;
watch(search, async (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await loadRelaciones(1, newSearch);
  }, 900);
});

const loadRelaciones = async (page, query = null) => {
  try {
    const result = await relaciones.getRelaciones(page, search.value, props.extraFilters);
    
    relacionesList.value = result.relaciones || [];
    totalPages.value = result.totalPages || 0;
    currentPage.value = page;

    if (!result.success) {
      totalPages.value = 0;
      relacionesList.value = [];
      currentPage.value = 1;
      return;
    }

    document.getElementById("buscador")?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (error) {
    console.error("Error al cargar relaciones laborales:", error);
    relacionesList.value = [];
    totalPages.value = 0;
    currentPage.value = 1;
  }
};

const selectRelacion = (relacion) => {
  emit('selectedRelacion', relacion);
};

function nextPage() {
  if (currentPage.value < totalPages.value) loadRelaciones(currentPage.value + 1);
}

function prevPage() {
  if (currentPage.value > 1) loadRelaciones(currentPage.value - 1);
}
</script>

<style scoped></style>