<template>
  <div class="w-full max-w-3xl mx-auto mt-8 bg-white rounded shadow p-6">
    <h2 class="text-xl font-bold mb-4">Registro de Asistencia</h2>
    <div v-if="loading" class="text-center py-4">Cargando estudiantes...</div>
    <div v-else-if="error" class="text-center text-red-500 py-4">{{ error }}</div>
    <div v-else>
      <div class="mb-4">
        <strong>Asignatura:</strong> {{ asignatura?.nombre }}<br>
        <strong>Bloque:</strong> {{ bloqueHorario?.dia }} {{ bloqueHorario?.hora_inicio }} - {{ bloqueHorario?.hora_fin }}<br>
        <strong>Fecha:</strong> {{ fechaActual }}
      </div>
      <form @submit.prevent="enviarAsistencia">
        <table class="min-w-full border border-gray-300 mb-4">
          <thead class="bg-gray-100">
            <tr>
              <th class="py-2 px-4 border">Estudiante</th>
              <th class="py-2 px-4 border">Estado</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(est, idx) in estudiantes" :key="est.id">
              <td class="py-2 px-4 border">{{ est.primer_nombre }} {{ est.apellido_paterno }}</td>
              <td class="py-2 px-4 border">
                <select v-model="asistencia[est.id]" class="border rounded px-2 py-1">
                  <option value="presente">Presente</option>
                  <option value="ausente">Ausente</option>
                  <option value="atraso">Atraso</option>
                </select>
              </td>
            </tr>
          </tbody>
        </table>
        <button type="submit" class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">Registrar Asistencia</button>
      </form>
      <div v-if="success" class="text-green-600 mt-4">¡Asistencia registrada correctamente!</div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import asistenciaService from '../services/asistenciaService';
import estudiantesService from '../services/estudiantes'; 
import asignaturaService from '../services/asignaturaService';
import bloquesService from '../services/bloquesService';
import { useUserStore } from '../stores/userStore';

const route = useRoute();
const userStore = useUserStore();
const loading = ref(true);
const error = ref('');
const success = ref(false);
const estudiantes = ref([]);
const asistencia = ref({});
const asignatura = ref(null);
const bloqueHorario = ref(null);
const fechaActual = new Date().toISOString().slice(0, 10);

const asignaturaId = route.query.asignatura_id;
const bloqueId = route.query.bloque_id;

onMounted(async () => {
  loading.value = true;
  error.value = '';
  try {
    // Obtener datos de asignatura y bloque
    const asigResp = await asignaturaService.getAsignaturaById(asignaturaId);
    asignatura.value = asigResp;
    const bloqueResp = await bloquesService.retrieve(bloqueId);
    bloqueHorario.value = bloqueResp.data;
    // Obtener estudiantes inscritos en la asignatura y bloque usando el servicio centralizado
    const resp = await estudiantesService.getEstudiantes(1, null, { asignatura: asignaturaId, bloque_horario: bloqueId });
    estudiantes.value = resp.estudiantes;
    // Inicializar asistencia
    estudiantes.value.forEach(est => {
      asistencia.value[est.id] = 'presente';
    });
  } catch (e) {
    error.value = e?.response?.data?.error || 'Error al cargar los estudiantes';
  }
  loading.value = false;
});

const enviarAsistencia = async () => {
  success.value = false;
  error.value = '';
  try {
    const registros = estudiantes.value.map(est => ({
      docente: userStore.id,
      estudiante: est.id,
      asignatura: asignaturaId,
      bloque_horario: bloqueId,
      fecha: fechaActual,
      estado: asistencia.value[est.id],
    }));
    // Enviar cada registro (puedes optimizar con un endpoint batch si lo implementas)
    for (const reg of registros) {
      await asistenciaService.create(reg);
    }
    success.value = true;
  } catch (e) {
    error.value = e?.response?.data?.error || 'Error al registrar la asistencia';
  }
};
</script>
