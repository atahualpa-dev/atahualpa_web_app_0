<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center">
    <div>
      <SideBarView />
    </div>
    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
      <div class="w-full max-w-2xl mx-auto mt-8 p-4 bg-white rounded shadow">
        <h2 class="text-xl font-bold mb-4 text-center">Mi Horario</h2>
        <div v-if="loading" class="text-center py-4">Cargando horario...</div>
        <div v-else-if="error" class="text-center text-red-500 py-4">{{ error }}</div>
        <div v-else-if="horario.length === 0" class="text-center py-4">No tienes horario asignado para el periodo lectivo actual.</div>
        <table v-else class="min-w-full border border-gray-300">
          <thead class="bg-gray-100">
            <tr>
              <th class="px-3 py-2 border">Bloque horario</th>
              <th class="px-3 py-2 border">Asignatura</th>
              <th class="px-3 py-2 border">Grado</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(item, idx) in horario" :key="idx">
              <td class="px-3 py-2 border">{{ item.bloque_horario.descripcion }}</td>
              <td class="px-3 py-2 border">{{ item.asignatura.nombre }}</td>
              <td class="px-3 py-2 border">{{ item.grado.descripcion }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import horarioService from '../services/horariosService';
import SideBarView from '../components/SideBarView.vue';

const horario = ref([]);
const loading = ref(true);
const error = ref('');

onMounted(async () => {
  loading.value = true;
  error.value = '';
  try {
    const resp = await horarioService.getMiHorarioDocente();
    horario.value = resp?.horario || [];
  } catch (e) {
    error.value = e?.response?.data?.error || 'Error al cargar el horario';
  }
  loading.value = false;
});
</script>

<style scoped>
table {
  font-size: 0.95rem;
}
</style>
