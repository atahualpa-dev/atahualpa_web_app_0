<template>
  <SideBarView />
  <div class="justificaciones-main-container justificaciones-main-centered">
    <h2 class="justificaciones-h2">Justificaciones de asistencia</h2>
    <div v-if="loading" class="flex justify-center items-center py-8">
      <span class="loader"></span>
      <span class="ml-2 text-gray-500">Cargando...</span>
    </div>
    <div v-else-if="error" class="text-center text-red-500 py-4">{{ error }}</div>
    <div v-else>
      <div v-if="asistencias.length === 0" class="text-center text-gray-500 py-8">
        No hay faltas o atrasos injustificados pendientes.
      </div>
      <div v-else class="overflow-x-auto">
        <table class="justificaciones-table">
          <thead>
            <tr>
              <th>Estudiante</th>
              <th>Fecha</th>
              <th>Materia</th>
              <th>Grado/Paralelo</th>
              <th>Estado</th>
              <th>Observaciones</th>
              <th>Acción</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="asistencia in asistencias" :key="asistencia.id">
              <td>{{ asistencia.estudiante_nombre }}</td>
              <td>{{ asistencia.fecha }}</td>
              <td>{{ asistencia.asignatura_nombre }}</td>
              <td>{{ asistencia.grado_nombre }}</td>
              <td>
                <span :class="{
                  'text-red-600': asistencia.estado === 'ausente',
                  'text-yellow-600': asistencia.estado === 'atraso'
                }">
                  {{ asistencia.estado.charAt(0).toUpperCase() + asistencia.estado.slice(1) }}
                </span>
              </td>
              <td>
                <input v-model="asistencia.observaciones" class="justificaciones-input" type="text" placeholder="Observaciones..." />
              </td>
              <td>
                <button @click="guardarJustificacion(asistencia)" class="justificaciones-btn-guardar" :disabled="guardando[asistencia.id]">
                  Justificar
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <div v-if="success" class="text-green-600 mt-4">
        El estudiante <b>{{ successEstudiante }}</b> fue justificado correctamente.
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import asistenciaService from '../services/asistenciaService';
import estudiantesService from '../services/estudiantes';
import asignaturaService from '../services/asignaturaService';
import { useUserStore } from '../stores/userStore';

const userStore = useUserStore();
const loading = ref(true);
const error = ref('');
const success = ref(false);
const successEstudiante = ref('');
const asistencias = ref([]);
const guardando = ref({});

const cargarAsistencias = async () => {
  loading.value = true;
  error.value = '';
  try {
    const resp = await asistenciaService.listFaltasAtrasos();
    // Enriquecer con nombres de estudiante, asignatura, grado/paralelo
    asistencias.value = resp.data.map(a => ({
      ...a,
      observaciones: a.observaciones || ''
    }));
  } catch (e) {
    error.value = 'Error al cargar asistencias.';
  }
  loading.value = false;
};

const guardarJustificacion = async (asistencia) => {
  guardando.value[asistencia.id] = true;
  try {
    await asistenciaService.partialUpdate(asistencia.id, {
      justificacion: 'Justificado por administración',
      observaciones: asistencia.observaciones,
    });
    successEstudiante.value = asistencia.estudiante_nombre;
    success.value = true;
    setTimeout(() => {
      success.value = false;
      successEstudiante.value = '';
    }, 2000);
    await cargarAsistencias();
  } catch (e) {
    error.value = 'Error al guardar la justificación.';
  }
  guardando.value[asistencia.id] = false;
};

onMounted(() => {
  const esAdmin = userStore.is_staff || (userStore.groups && userStore.groups.includes('administrativo'));
  if (!esAdmin) {
    error.value = 'Solo los usuarios administrativos pueden acceder a esta sección.';
    loading.value = false;
    return;
  }
  cargarAsistencias();
});
</script>

<style scoped>
.justificaciones-main-container {
  width: 100vw;
  max-width: 900px;
  margin: 2rem 0 0 0;
  background: #fff;
  border-radius: 1rem;
  box-shadow: 0 2px 16px 0 rgba(0,0,0,0.08);
  padding: 2rem 1.5rem 2.5rem 1.5rem;
}
.justificaciones-main-centered {
  margin-left: 0;
}
@media (min-width: 768px) {
  .justificaciones-main-container {
    width: 100%;
    max-width: 900px;
    margin: 2rem 0 0 0;
  }
  .justificaciones-main-centered {
    margin-left: 25%;
  }
}
@media (min-width: 1024px) {
  .justificaciones-main-centered {
    margin-left: 20%;
  }
}
.justificaciones-h2 {
  font-size: 1.25rem;
  margin-top: 0.5rem;
  text-align: center;
  text-transform: capitalize;
  padding: 0.5rem 1rem;
  background: #f8fafc;
  border-radius: 0.5rem;
  border: 3px solid #0369a1;
  border-bottom-width: 6px;
  font-weight: 600;
  letter-spacing: 0.01em;
  margin-bottom: 1.5rem;
}
.justificaciones-table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  font-size: 0.95rem;
  box-shadow: 0 1px 4px 0 rgba(0,0,0,0.04);
}
.justificaciones-table th, .justificaciones-table td {
  border: 1px solid #e2e8f0;
  padding: 0.75rem 1rem;
  text-align: left;
}
.justificaciones-table th {
  background: #f1f5f9;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 0.95rem;
}
.justificaciones-select, .justificaciones-input {
  border: 1.5px solid #cbd5e1;
  border-radius: 0.375rem;
  padding: 0.35rem 0.75rem;
  font-size: 1rem;
  background: #f9fafb;
  outline: none;
  min-width: 100px;
}
.justificaciones-btn-guardar {
  background: #0369a1;
  color: #fff;
  padding: 0.4rem 1rem;
  border-radius: 0.5rem;
  font-weight: 500;
  font-size: 0.95rem;
  margin-top: 0.2rem;
  transition: background 0.2s;
  border: none;
}
.justificaciones-btn-guardar:hover {
  background: #0ea5e9;
}
.loader {
  border: 4px solid #e5e7eb;
  border-top: 4px solid #0369a1;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  animation: spin 1s linear infinite;
  display: inline-block;
}
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>
