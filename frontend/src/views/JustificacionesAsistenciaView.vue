<template>
  <SideBarView />
  <!-- Notificación -->
  <div v-show="notificacionActiva" class="fixed top-3 right-3 z-50">
    <Notificacion
      :message="mensajeNotificacion"
      :type="notificationType"
      @close-notification="notificacionActiva = false">
    </Notificacion>
  </div>
   
  <div class="justificaciones-main-container justificaciones-main-centered relative">
  
    <!-- Lista de estudiantes con 3+ faltas/atrasos -->
    <div v-if="mostrarListaEstudiantes && esAdmin" class="absolute right-0 top-20 z-50 bg-white border border-gray-300 rounded-lg shadow-lg p-4 w-96 max-h-96 overflow-y-auto">
      <h3 class="font-bold mb-2 text-lg">Estudiantes con mas de 3 faltas/atrasos injustificados</h3>
      <ul>
        <li v-for="item in estudiantesConTresFaltas" :key="item.estudiante">
          <div class="mb-2">
            <span class="font-semibold">{{ item.estudiante }}</span>
            <ul class="ml-4 list-disc">
              <li v-for="falta in item.faltas" :key="falta.id">
                {{ falta.fecha }} - {{ falta.estado }} - {{ falta.asignatura_nombre }}
              </li>
            </ul>
          </div>
        </li>
      </ul>
      <div v-if="estudiantesConTresFaltas.length === 0" class="text-gray-500">No hay estudiantes con 3 o más faltas/atrasos injustificados.</div>
      <button class="mt-2 px-3 py-1 bg-blue-600 text-white rounded hover:bg-blue-700" @click="mostrarListaEstudiantes = false">Cerrar</button>
    </div>
    <h2 class="justificaciones-h2">Justificaciones de asistencia</h2>
     <!-- Icono de notificación de faltas/atrasos -->
    <div v-if="esAdmin" class="absolute left-50 top-12 z-30 group">
      <button @click="mostrarListaEstudiantes = !mostrarListaEstudiantes" class="relative">
        <img :src="iconoJustificacion" class="w-9 h-9" alt="Notificaciones de justificación" />
        <span v-if="estudiantesConTresFaltas.length > 0" class="text-white bg-red-600 rounded-full text-xs absolute right-0 top-0 px-2 py-0.5">{{ estudiantesConTresFaltas.length }}</span>
      </button>
      <span class="absolute top-full left-0 mt-2 bg-black text-white text-xs px-2 py-1 rounded opacity-0 group-hover:opacity-100 transition-opacity duration-300">
        Estudiantes con mas de 3 faltas/atrasos injustificados
      </span>
    </div>
    <div v-if="loading" class="flex justify-center items-center py-8">
      <span class="loader"></span>
      <span class="ml-2 text-gray-500">Cargando...</span>
    </div>
    <div v-else-if="error" class="text-center text-red-500 py-4">{{ error }}</div>
    <div v-else>
      <!-- Mensaje visual si no hay estudiantes por justificar -->
      <div v-if="asistencias.length === 0 && !loading" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center mx-auto">
        <div class="flex justify-center mb-4">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
          </svg>
        </div>
        <h3 class="text-xl font-semibold text-gray-800 mb-2">No existen datos registrados</h3>
        <p class="text-gray-600 mb-4">No hay estudiantes con faltas o atrasos injustificados pendientes para mostrar en este momento.</p>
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
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import Notificacion from '../components/Notificacion.vue';
import asistenciaService from '../services/asistenciaService';
import estudiantesService from '../services/estudiantes';
import asignaturaService from '../services/asignaturaService';
import { useUserStore } from '../stores/userStore';
import iconoJustificacion from '../assets/icons/notification-icon.ico';

const userStore = useUserStore();
const loading = ref(true);
const error = ref('');
const asistencias = ref([]);
const guardando = ref({});

// Notificación
const notificacionActiva = ref(false);
const mensajeNotificacion = ref('');
const notificationType = ref('success');

// Estado para mostrar la lista de estudiantes con 3+ faltas/atrasos
const mostrarListaEstudiantes = ref(false);

// Computed para saber si es admin
const esAdmin = computed(() => userStore.is_staff || (userStore.groups && userStore.groups.includes('administrativo')));

// Computed para estudiantes con 3+ faltas/atrasos injustificados
const estudiantesConTresFaltas = computed(() => {
  // Agrupar por estudiante
  const agrupado = {};
  for (const a of asistencias.value) {
    if (!agrupado[a.estudiante_nombre]) agrupado[a.estudiante_nombre] = [];
    if (a.estado === 'ausente' || a.estado === 'atraso') {
      agrupado[a.estudiante_nombre].push(a);
    }
  }
  // Filtrar los que tienen 3 o más
  return Object.entries(agrupado)
    .filter(([_, faltas]) => faltas.length >= 3)
    .map(([estudiante, faltas]) => ({ estudiante, faltas }));
});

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

const mostrarNotificacion = (result, estudiante) => {
  notificacionActiva.value = true;
  notificationType.value = result ? 'success' : 'error';
  mensajeNotificacion.value = result
    ? `El estudiante ${estudiante} fue justificado correctamente.`
    : 'Error al guardar la justificación.';
  setTimeout(() => {
    notificacionActiva.value = false;
  }, 5000);
};

const guardarJustificacion = async (asistencia) => {
  guardando.value[asistencia.id] = true;
  try {
    await asistenciaService.partialUpdate(asistencia.id, {
      justificacion: 'Justificado por administración',
      observaciones: asistencia.observaciones,
    });
    mostrarNotificacion(true, asistencia.estudiante_nombre);
    await cargarAsistencias();
  } catch (e) {
    mostrarNotificacion(false, asistencia.estudiante_nombre);
  }
  guardando.value[asistencia.id] = false;
};

onMounted(() => {
  if (!esAdmin.value) {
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
