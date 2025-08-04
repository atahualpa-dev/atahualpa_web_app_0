<template>
  <section
    class="relative border-2 border-gray-300 bg-gray-100 rounded-lg shadow-lg p-4 overflow-y-auto overflow-x-hidden"
  >
    <form id="buscador">
      <button
        class="absolute top-0 right-2 text-gray-500 text-3xl hover:text-gray-700"
        @click.prevent="selectEstudiante(null)"
      >
        &times;
      </button>

      <input
        class="bg-white border-2 w-full text-sm p-1 outline-none focus:ring-2 rounded-lg mt-3 text-gray-600 focus:ring-amber-400"
        type="text"
        placeholder="Buscar estudiantes..."
        v-model="search"
      />
    </form>

    <div id="lista-estudiantes" class="h-[10vh] lg:h-[20vh]">
      <p
        v-if="estudiantes.length === 0"
        class="text-sm text-center text-red-500 font-medium mt-2"
      >
        No se encontraron estudiantes
      </p>

      <ul v-else class="px-2 mt-2">
        <li
          v-for="estudiante in estudiantes"
          :key="estudiante.id"
          class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          @click="selectEstudiante(estudiante)"
        >
          {{ getNombreCompleto(estudiante) }}
          <span class="text-xs text-emerald-700">
            ({{ estudiante.cedula }})
          </span>
        </li>
      </ul>

      <div class="flex justify-start gap-1 mt-1">
        <button
          class="px-2 py-1 rounded"
          :disabled="currentPage === 1"
          @click.prevent="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 }"
        >
          <img :src="backArrowIcon" alt="anterior" class="w-8 h-8 hover:scale-105" />
        </button>

        <button
          class="px-2 py-1 rounded"
          :disabled="currentPage >= totalPages || estudiantes.length === 0"
          @click.prevent="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || estudiantes.length === 0 }"
        >
          <img :src="nextArrowIcon" alt="siguiente" class="w-8 h-8 hover:scale-110" />
        </button>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import estudianteService from '../../services/estudiantes';
import backArrowIcon from '../../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../../assets/icons/next-arrow-icon.ico';

const estudiantes = ref([]);
const totalPages = ref(0);
const currentPage = ref(1);
const search = ref('');


const emit = defineEmits(['selected-estudiante']);

const props = defineProps({
  extraFilters: {
    type: Object,
    default: () => ({}),
  },
});

onMounted(() => {
  loadEstudiantes(1);
});

let debounceTimer = null;
watch(search, async () => {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(async () => {
    await loadEstudiantes(1, search.value);
  }, 900);
});

const loadEstudiantes = async (page, query = null) => {
  const result = await estudianteService.getEstudiantes(page, query, props.extraFilters);
  estudiantes.value = result.estudiantes;
  totalPages.value = result.totalPages;
  currentPage.value = page;

  if (!result.success) {
    estudiantes.value = [];
    totalPages.value = 0;
    currentPage.value = 1;
  }

  document.getElementById('buscador')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
};

const selectEstudiante = (estudiante) => {
  emit('selected-estudiante', estudiante);
};

const getNombreCompleto = (e) => {
  const nombres = `${e.primer_nombre} ${e.segundo_nombre || ''}`.trim();
  const apellidos = `${e.apellido_paterno} ${e.apellido_materno || ''}`.trim();
  return `${nombres} ${apellidos}`;
};

function nextPage() {
  if (currentPage.value < totalPages.value) {
    loadEstudiantes(currentPage.value + 1);
  }
}

function prevPage() {
  if (currentPage.value > 1) {
    loadEstudiantes(currentPage.value - 1);
  }
}
</script>

<style scoped></style>
