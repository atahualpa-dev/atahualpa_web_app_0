<template>
  <section
    class="relative border-2 border-gray-300 bg-gray-100 rounded-lg shadow-lg p-4 overflow-y-auto overflow-x-hidden"
  >
    <form id="buscador">
      <button
        class="absolute top-0 right-2 text-gray-500 text-3xl hover:text-gray-700"
        @click.prevent="emit('close')"
      >
        &times;
      </button>
      <input
        class="bg-white border-2 w-full text-sm p-1 outline-none focus:ring-2 rounded-lg mt-3 text-gray-600 focus:ring-amber-400"
        type="text"
        placeholder="Buscar especialidades..."
        v-model="search"
      />
    </form>

    <div id="lista-especialidades" class="h-[10vh] lg:h-[20vh]">
      <p
        v-if="especialidades.length === 0"
        class="text-sm text-center text-red-500 font-medium mt-2"
      >
        No se encontraron especialidades
      </p>
      
      <ul v-else-if="mode === 'single-selection'" class="px-2 mt-2">
        <li
          v-for="especialidad in especialidades"
          :key="especialidad.id"
          class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          @click="selectEspecialidad(especialidad)"
        >
          {{ especialidad.nombre }}
          <span v-if="especialidad.descripcion" class="text-xs text-gray-400">({{ especialidad.descripcion }})</span>
        </li>
      </ul>

      <div v-else-if="mode === 'multiple-selection'" class="px-2 mt-2">
        <ul>
          <li
            v-for="especialidad in especialidades"
            :key="especialidad.id"
            class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          >
            <input type="checkbox" class="mr-2" :value="especialidad" v-model="selectedEspecialidadesMulti">
            {{ especialidad.nombre }}
            <span v-if="especialidad.descripcion" class="text-xs text-gray-400">({{ especialidad.descripcion }})</span>
          </li>
        </ul>
        <div class="flex flex-wrap w-full justify-end">
          <button
            class="text-base bg-emerald-500 text-white hover:bg-emerald-600 font-medium px-3 py-0.5 rounded-lg"
            @click="selectEspecialidadesMulti"
          >
            Ok
          </button>
        </div>
      </div>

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
          :disabled="currentPage >= totalPages || especialidades.length === 0"
          @click.prevent="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || especialidades.length === 0 }"
        >
          <img :src="nextArrowIcon" alt="next page" class="w-8 h-8 hover:scale-110" />
        </button>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import especialidadesService from '../../services/especialidades';
import backArrowIcon from '../../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../../assets/icons/next-arrow-icon.ico';

const especialidades = ref([]);
const totalPages = ref(0);
const currentPage = ref(1);
const search = ref('');
const mode = ref('single-selection');
const selectedEspecialidadesMulti = ref([]);

const emit = defineEmits(['selectedEspecialidad', 'selectedEspecialidadesMulti', 'close']);

const props = defineProps({
  extraFilters: {
    type: Object,
    default: null,
    required: false,
  },
  mode: {
    type: String,
    default: 'single-selection', // multiple-selection
    required: false,
  },
});

onMounted(() => {
  loadEspecialidades(1);
  if (props.mode) {
    mode.value = props.mode;
  }
});

let debouncerTimer = null;
watch(search, async (newSearch) => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await loadEspecialidades(1, newSearch);
  }, 900);
});

const loadEspecialidades = async (page, query = null) => {
  try {
    const result = await especialidadesService.getEspecialidades(page, search.value, props.extraFilters);
    
    especialidades.value = result.especialidades || [];
    totalPages.value = result.totalPages || 0;
    currentPage.value = page;

    if (!result.success) {
      totalPages.value = 0;
      especialidades.value = [];
      currentPage.value = 1;
      return;
    }

    document.getElementById("buscador")?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (error) {
    console.error("Error al cargar especialidades:", error);
    especialidades.value = [];
    totalPages.value = 0;
    currentPage.value = 1;
  }
};

const selectEspecialidad = (especialidad) => {
  if (mode.value === 'single-selection') {
    emit('selectedEspecialidad', especialidad);
    emit('close');
  }
};

const selectEspecialidadesMulti = () => {
  if (mode.value === 'multiple-selection') {
    emit('selectedEspecialidadesMulti', selectedEspecialidadesMulti.value);
    emit('close');
  }
};

function nextPage() {
  if (currentPage.value < totalPages.value) loadEspecialidades(currentPage.value + 1);
}

function prevPage() {
  if (currentPage.value > 1) loadEspecialidades(currentPage.value - 1);
}
</script>

<style scoped></style>