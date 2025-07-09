<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center">
    <div>
      <SideBarView />
    </div>

    <div v-if="visibleForm" class="absolute inset-0 z-40 bg-black bg-opacity-50 flex items-center justify-center">
      <FormularioCurso 
        :mode="mode"
        :visibleForm="visibleForm"
        :cursoData="cursoData"
        @success="handleCloseForm"
        @shouldReload="loadCursos(currentPage)" />
    </div>

    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
      <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Registro de cursos
      </h2>

      <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
        <input class="base-input w-full md:w-2/5 border-2 border-gray-400" 
          maxlength="150"
          type="text"
          placeholder="Buscar cursos"
          v-model="search" />
        <button class="base-button py-2 text-sm px-3 hover:scale-100" @click="abrirFormularioNuevo">
          + Nuevo curso
        </button>
      </section>

      <section class="mt-2 md:mt-3 min-w-full px-3 overflow-x-auto md:overflow-visible">
        <div v-if="loading" class="text-center py-8">Cargando cursos...</div>
        <div v-else-if="errorLoading" class="text-red-500 text-center py-8">Error al cargar los cursos</div>
        <table v-else class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
          <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
            <tr>
              <th class="py-2 px-4">Nombre</th>
              <th class="py-2 px-4">Subnivel</th>
              <th class="py-2 px-4">Activo</th>
              <th class="py-2 px-4">Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="curso in cursos" :key="curso.id"
              class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-2 md:mb-0 align-top">
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Nombre">{{ curso.nombre }}</td>
              <td class="py-2 px-4 block md:table-cell font-normal" data-label="Subnivel">{{ curso.subnivel || 'Ninguno' }}</td>
              <td class="py-2 px-4 block md:table-cell font-medium" data-label="Activo"
                  :class="curso.activo ? 'text-green-600' : 'text-red-600'">
                {{ curso.activo ? 'Activo' : 'Inactivo' }}
              </td>
              <td class="py-2 px-4 block md:table-cell" data-label="Acciones">
                <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                  <button @click="abrirFormularioEditar(curso)"
                    class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs">
                    <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                  </button>
                  <button @click="confirmarEliminar(curso)"
                    class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs">
                    <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </section>

      <div class="flex justify-center items-center gap-2 mt-4">
        <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 }">
          <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
        </button>
        <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
        <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || cursos.length === 0"
          @click="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || cursos.length === 0 }">
          <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
        </button>
      </div>
    </main>

    <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <VentanaConfirmacion :message="confirmationMessage" @response="handleConfirmationResponse" />
    </div>

    <div v-if="visibleNotification" class="fixed top-3 right-3 z-50">
      <Notificacion :message="notificationMessage" :type="notificationType" @close-notification="visibleNotification = false" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import FormularioCurso from '../components/cursos/FormularioCurso.vue';
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
import Notificacion from '../components/Notificacion.vue';
import cursoService from '../services/cursoService';
import editIcon from '../assets/icons/edit-icon.ico';
import deleteIcon from '../assets/icons/delete-icon.ico';
import backArrowIcon from '../assets/icons/back-arrow-icon.ico';
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico';

const visibleForm = ref(false);
const visibleConfirmationView = ref(false);
const visibleNotification = ref(false);
const mode = ref('create');
const pendingAction = ref('');
const cursos = ref([]);
const cursoEliminar = ref(null);
const totalPages = ref(0);
const currentPage = ref(1);
const cursoData = ref({});
const search = ref('');
const loading = ref(true);
const errorLoading = ref(false);
const confirmationMessage = ref('');
const notificationMessage = ref('');
const notificationType = ref('');

onMounted(() => {
  loadCursos(1);
});

watch(() => search.value, (newSearch) => {
  setTimeout(async () => {
    await loadCursos(1, newSearch);
  }, 900);
});

const loadCursos = async (page, query = null) => {
  const result = await cursoService.getCursos(page, query);
  cursos.value = result.cursos;
  totalPages.value = result.totalPages;
  currentPage.value = page;
  if (!result.success) {
    loading.value = false;
    errorLoading.value = true;
  } else {
    loading.value = false;
  }
};

const abrirFormularioNuevo = () => {
  visibleForm.value = true;
  mode.value = 'create';
  cursoData.value = {};
};

const abrirFormularioEditar = (curso) => {
  visibleForm.value = true;
  mode.value = 'update';
  cursoData.value = curso;
};

const confirmarEliminar = (curso) => {
  pendingAction.value = 'eliminar';
  cursoEliminar.value = curso;
  confirmationMessage.value = '¿Seguro que deseas eliminar este curso?';
  visibleConfirmationView.value = true;
};

const handleConfirmationResponse = async (response) => {
  visibleConfirmationView.value = false;
  if (!response) return;
  const result = await cursoService.deleteCurso(cursoEliminar.value.id);
  handleNotification(result);
  if (result) await loadCursos(currentPage.value);
};

const handleCloseForm = async (success) => {
  visibleForm.value = false;
  handleNotification(success);
  if (success) await loadCursos(currentPage.value);
};

function handleNotification(result, message) {
  visibleNotification.value = true;
  if (result) {
    notificationType.value = 'success';
    notificationMessage.value = message || 'Datos guardados correctamente';
  } else if (result === false) {
    notificationType.value = 'error';
    notificationMessage.value = message || 'Error al guardar los datos';
  } else {
    visibleNotification.value = false;
  }
}

function nextPage() {
  if (currentPage.value < totalPages.value) loadCursos(currentPage.value + 1);
}

function prevPage() {
  if (currentPage.value > 1) loadCursos(currentPage.value - 1);
}
</script>

<style scoped>
@media (max-width: 1024px) {
  table, tbody, td, tr {
    display: block;
  }
  td {
    padding: 8px 4px;
  }
  td[data-label]::before {
    content: attr(data-label);
    font-weight: bold;
    display: block;
    margin-bottom: 0.25rem;
  }
  th {
    display: none;
  }
}
</style>
