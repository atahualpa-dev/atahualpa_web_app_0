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
        placeholder="Buscar usuarios..."
        v-model="search"
      />
    </form>

    <div id="lista-usuarios" class="h-[10vh] lg:h-[20vh]">
      <p
        v-if="usuarios.length === 0"
        class="text-sm text-center text-red-500 font-medium mt-2"
      >
        No se encontraron usuarios
      </p>
      
      <ul v-else-if="mode === 'single-selection'" class="px-2 mt-2">
        <li
          v-for="user in usuarios"
          :key="user.id"
          class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          @click="selectUser(user)"
        >
          {{ user.username }} — {{ user.first_name }} {{ user.last_name }}
        </li>
      </ul>

      <div v-else-if="mode === 'multiple-selection'" class="px-2 mt-2">
        <ul>
          <li
            v-for="user in usuarios"
            :key="user.id"
            class="text-sm text-gray-500 font-medium m-0.5 py-0.5 hover:bg-amber-100 rounded-lg hover:cursor-pointer"
          >
            <input type="checkbox" class="mr-2" :value="user" v-model="selectedUsersMulti">
            {{ user.username }} — {{ user.first_name }} {{ user.last_name }}
          </li>
        </ul>
        <div class="flex flex-wrap w-full justify-end">
          <button
            class="text-base bg-emerald-500 text-white hover:bg-emerald-600 font-medium px-3 py-0.5 rounded-lg"
            @click="selectUsersMulti"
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
          <img :src="backArrowIcon" alt="página anterior" class="w-8 h-8 hover:scale-105" />
        </button>
        <button
          class="px-2 py-1 rounded"
          :disabled="currentPage >= totalPages || usuarios.length === 0"
          @click.prevent="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || usuarios.length === 0 }"
        >
          <img :src="nextArrowIcon" alt="página siguiente" class="w-8 h-8 hover:scale-110" />
        </button>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import userService from '../../services/userService';
import backArrowIcon from '../../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../../assets/icons/next-arrow-icon.ico';

const usuarios = ref([]);
const totalPages = ref(0);
const currentPage = ref(1);
const search = ref('');
const mode = ref('single-selection');
const selectedUsersMulti = ref([]);

const emit = defineEmits(['selectedUser', 'selectedUsersMulti', 'close']);

const props = defineProps({
  extraFilters: {
    type: Object,
    default: () => ({}),
  },
  mode: {
    type: String,
    default: 'single-selection', // multiple-selection
    required: false,
  },
});

onMounted(() => {
  loadUsuarios(1);
  if (props.mode) {
    mode.value = props.mode;
  }
});

let debouncerTimer = null;
watch(search, async () => {
  clearTimeout(debouncerTimer);
  debouncerTimer = setTimeout(async () => {
    await loadUsuarios(1);
  }, 900);
});

const loadUsuarios = async (page = 1, query = null, extraFilters = {}) => {
  const result = await userService.getUsersCustom(page, search.value, {...props.extraFilters, ...extraFilters});
  usuarios.value = result.users;
  totalPages.value = result.totalPages;
  currentPage.value = page;
  document.getElementById("buscador")?.scrollIntoView({ behavior: 'smooth', block: 'start' });
};

const selectUser = (user) => {
  if (mode.value === 'single-selection') {
    emit('selectedUser', user);
    emit('close');
  }
};

const selectUsersMulti = () => {
  if (mode.value === 'multiple-selection') {
    emit('selectedUsersMulti', selectedUsersMulti.value);
    emit('close');
  }
};

const nextPage = () => {
  if (currentPage.value < totalPages.value) {
    loadUsuarios(currentPage.value + 1);
  }
};

const prevPage = () => {
  if (currentPage.value > 1) {
    loadUsuarios(currentPage.value - 1);
  }
};
</script>

<style scoped></style>