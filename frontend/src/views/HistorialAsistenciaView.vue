<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center">
    <div>
      <SideBarView />
    </div>
    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
      <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-4xl max-h-[90vh] overflow-y-auto mt-4">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
          <h2 class="text-lg font-semibold text-gray-800 text-center w-full">Historial de Asistencia Estudiantil</h2>
        </div>
        <section class="px-4 py-2 overflow-x-auto md:overflow-x-hidden">
          <template v-if="!userStore.docente_primer_nombre || !userStore.docente_apellido_paterno">
            <!-- Mensaje visual si no existe docente asociado -->
            <div class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center mx-auto">
              <div class="flex justify-center mb-4">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                </svg>
              </div>
              <h3 class="text-xl font-semibold text-gray-800 mb-2">No existen datos registrados</h3>
              <p class="text-gray-600 mb-4">No existe un docente asociado a este usuario.</p>
            </div>
          </template>
          <template v-else>
            <div class="flex flex-col sm:flex-row justify-between items-center mb-4 gap-y-2 gap-x-4">
              <div v-if="nombreDocente" class="text-base text-blue-900 font-semibold text-center sm:text-left">Historial docente: {{ nombreDocente }}</div>
              <div class="flex items-center gap-3">
                <label class="font-medium mr-2">Semana:</label>
                <input type="week" v-model="semana" @change="cambiarSemana" class="border rounded px-2 py-1" />
              </div>
            </div>
            <div v-if="loading" class="text-center py-4">Cargando horario...</div>
            <div v-else-if="error" class="text-center text-red-500 py-4">{{ error }}</div>
            <div v-else-if="horario.length === 0" class="bg-white w-full mt-8 max-w-3xl rounded-xl shadow-md border border-gray-200 p-6 text-center mx-auto">
              <div class="flex justify-center mb-4">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 text-amber-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                </svg>
              </div>
              <h3 class="text-xl font-semibold text-gray-800 mb-2">No existen datos registrados</h3>
              <p class="text-gray-600 mb-4">No tienes horario asignado para el periodo lectivo actual.</p>
            </div>
            <table v-else class="min-w-full border border-gray-300">
              <thead class="bg-gray-100">
                <tr>
                  <th class="py-3 px-4 border border-gray-300 font-medium">Hora</th>
                  <th v-for="(dia, dIdx) in dias" :key="dIdx" class="py-3 px-4 border border-gray-300 font-medium">{{ formatDia(dia) }}</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(hora, hIdx) in horasUnicas" :key="hIdx" class="hover:bg-gray-50">
                  <td class="py-3 px-4 border border-gray-300 text-center bg-gray-50 font-medium">{{ formatHora(hora) }}</td>
                  <td v-for="(dia, dIdx) in dias" :key="`${hora}-${dIdx}`" class="p-2 border border-gray-300 min-h-[80px] min-w-[150px]">
                    <div v-for="(item, idx) in horarioPorDiaYHora[dia][hora]" :key="idx" class="mb-1 last:mb-0 bg-blue-50 border-l-4 border-blue-500 p-2 rounded cursor-pointer hover:bg-blue-100"
                      @click="mostrarHistorial(item)">
                      <p class="font-medium text-sm text-blue-800">{{ item.asignatura.nombre }}</p>
                      <p class="text-xs text-gray-700">
                        {{ item.grado?.curso ? item.grado.curso : 'Sin curso' }}<span v-if="item.grado?.paralelo"> {{ item.grado.paralelo }}</span>
                      </p>
                      <p class="text-xs text-gray-500 mt-1">{{ formatHora(item.bloque_horario.hora_inicio) }} - {{ formatHora(item.bloque_horario.hora_fin) }}</p>
                      <span class="text-xs text-blue-700 font-semibold block mt-1">Ver historial</span>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </template>
        </section>
      </div>
      <div v-if="historialVisible" class="fixed inset-0 z-50 flex items-center justify-center">
        <div class="absolute inset-0 bg-black opacity-30" @click="historialVisible = false"></div>
        <div 
          class="fixed left-1/2 top-1/2 bg-white rounded-lg shadow-2xl z-60 p-2 sm:p-4 w-[98vw] sm:w-full max-w-[98vw] sm:max-w-lg overflow-y-auto "
          style="transform:translate(-50%,-50%);max-height:96vh;box-sizing:border-box;">
          <div class="asistencia-info mb-4">
            <span><strong>Asignatura:</strong> {{ headerAsignatura }}</span>
            <span><strong>Día y hora:</strong> {{ headerDiaHora }}</span>
            <span><strong>Semana:</strong> {{ headerSemana }}</span>
            <span><strong>Fecha:</strong> {{ headerFecha }}</span>
          </div>
          <div class="mb-3 flex justify-end"><button class="asistencia-btn-gray" @click="historialVisible = false">Cerrar</button></div>
          <div v-if="cargandoHistorial" class="flex justify-center items-center py-6"><span class="loader"></span><span class="ml-2 text-gray-500">Cargando...</span></div>
          <div v-else-if="errorHistorial" class="mb-2 text-red-500 text-center">{{ errorHistorial }}</div>
          <div v-else>
            <div class="asistencia-table-container">
              <table class="asistencia-table">
                <thead style="position:sticky;top:0;background:#f1f5f9;z-index:2;">
                  <tr>
                    <th>Estudiante</th>
                    <th>Estado</th>
                    <th>Observaciones</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="(estudiante, idx) in estudiantesHistorial" :key="estudiante.id" :class="{'bg-gray-50': idx % 2 === 0}">
                    <td>
                      <span>
                        <!-- Flexible display: prefer prefixed/suffixed, else nombre, else id -->
                        <template v-if="estudiante.primer_nombre || estudiante.apellido_paterno">
                          {{ estudiante.primer_nombre || '' }} {{ estudiante.apellido_paterno || '' }}
                        </template>
                        <template v-else-if="estudiante.nombre">
                          {{ estudiante.nombre }}
                        </template>
                        <template v-else-if="estudiante.estudiante_nombre">
                          {{ estudiante.estudiante_nombre }}
                        </template>
                        <template v-else>{{ estudiante.id }}</template>
                      </span>
                    </td>
                    <td>
                      <span v-if="estudiante.justificacion"
                        class="px-2 py-1 text-xs font-semibold rounded-full bg-blue-100 text-blue-800">
                        Justificado
                      </span>
                      <span v-else :class="{
                        'text-green-700 font-semibold': estudiante.estado=='presente',
                        'text-red-700 font-semibold': estudiante.estado=='ausente',
                        'text-yellow-600 font-semibold': estudiante.estado=='atraso'
                      }">{{ estudiante.estado }}</span>
                    </td>
                    <td>
                      <span class="text-sm text-gray-600">{{ estudiante.observaciones }}</span>
                    </td>
                  </tr>
                  <tr v-if="estudiantesHistorial.length===0">
                    <td colspan="3" class="text-center py-2">No se ha registrado asistencia para este bloque y fecha.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import horarioService from '../services/horariosService';
import asistenciaService from '../services/asistenciaService';
import { useUserStore } from '../stores/userStore';

const horario = ref([]);
const loading = ref(true);
const error = ref('');
const semana = ref(weekActual());
const nombreDocente = ref('');
const userStore = useUserStore();

const dias = [ 'LUNES', 'MARTES', 'MIÉRCOLES', 'JUEVES', 'VIERNES' ];

const horasUnicas = computed(() => {
  const set = new Set();
  horario.value.forEach(item => set.add(item.bloque_horario.hora_inicio));
  return Array.from(set).sort();
});
const horarioPorDiaYHora = computed(() => {
  const result = {};
  dias.forEach(dia => {
    result[dia] = {};
    horasUnicas.value.forEach(hora => { result[dia][hora] = []; });
  });
  horario.value.forEach(item => {
    const dia = item.bloque_horario.dia?.toUpperCase();
    const hora = item.bloque_horario.hora_inicio;
    if (result[dia] && result[dia][hora]) result[dia][hora].push(item);
  });
  return result;
});
const formatDia = (dia) => {
  const map = { 'LUNES': 'Lunes','MARTES': 'Martes','MIÉRCOLES': 'Miércoles','JUEVES': 'Jueves','VIERNES': 'Viernes' };
  return map[dia] || dia;
};
const formatHora = (hora) => {
  if (!hora) return '';
  if (hora.includes('-')) return hora.split('-')[0].trim().slice(0,5);
  return hora.slice(0,5);
};
function weekActual() {
  const d = new Date();
  const year = d.getFullYear();
  const week = getWeek(d);
  return `${year}-W${week.toString().padStart(2,'0')}`;
}
function getWeek(date) {
  date = new Date(date.getTime());
  date.setHours(0,0,0,0);
  date.setDate(date.getDate() + 4 - (date.getDay()||7));
  const yearStart = new Date(date.getFullYear(),0,1);
  return Math.ceil((((date - yearStart) / 86400000) + 1)/7);
}

onMounted(async () => {
  loading.value = true;
  error.value = '';
  try {
    const resp = await horarioService.getMiHorarioDocente();
    horario.value = resp?.horario || [];
    if (userStore.docente_primer_nombre && userStore.docente_apellido_paterno)
      nombreDocente.value = `${userStore.docente_primer_nombre} ${userStore.docente_apellido_paterno}`.trim();
    else nombreDocente.value = 'Docente no identificado';
  } catch (e) {
    error.value = e?.response?.data?.error || 'Error al cargar el horario';
  }
  loading.value = false;
});

const historialVisible = ref(false);
const estudiantesHistorial = ref([]);
const infoBloque = ref('');
const headerAsignatura = ref('');
const headerDiaHora = ref('');
const headerSemana = ref('');
const headerFecha = ref('');
const cargandoHistorial = ref(false);
const errorHistorial = ref('');

function cambiarSemana() {
  // Aquí podrías reconsultar el horario si se requiere por semana (o ajustar fecha de consulta)
  // Este ejemplo asume que el horario es fijo y solo la consulta de historial cambia con la semana
}

import estudiantesService from '../services/estudiantes';

async function mostrarHistorial(item) {
  cargandoHistorial.value = true;
  errorHistorial.value = '';
  estudiantesHistorial.value = [];

  const fechaConsulta = fechaDeSemanaDia(semana.value, item.bloque_horario.dia);
  infoBloque.value = `${item.asignatura.nombre} - ${formatDia(item.bloque_horario.dia)} ${formatHora(item.bloque_horario.hora_inicio)} a ${formatHora(item.bloque_horario.hora_fin)} | Semana ${semana.value} | Fecha ${fechaConsulta}`;
  headerAsignatura.value = item.asignatura.nombre;
  headerDiaHora.value = `${formatDia(item.bloque_horario.dia)} ${formatHora(item.bloque_horario.hora_inicio)} a ${formatHora(item.bloque_horario.hora_fin)}`;
  headerSemana.value = semana.value;
  headerFecha.value = fechaConsulta;
  historialVisible.value = true;
  try {
    // Consultar registros de asistencia
    const params = {
      bloque_horario: item.bloque_horario.id,
      asignatura: item.asignatura.id,
      fecha: fechaConsulta,
      docente: userStore.id
    };
    const resp = await asistenciaService.list(params);
    const registros = Array.isArray(resp.data) ? resp.data : (resp.data.results || []);

    // Consultar info de estudiantes de este bloque/asignatura
    const estudiantesResp = await estudiantesService.getEstudiantes(1, null, { asignatura: item.asignatura.id, bloque_horario: item.bloque_horario.id });
    const estudiantesLista = estudiantesResp.estudiantes || [];
    const estudianteMap = {};
    estudiantesLista.forEach(est => {
      estudianteMap[est.id] = `${est.primer_nombre || ''} ${est.apellido_paterno || ''}`.trim();
    });

    estudiantesHistorial.value = registros.map(reg => ({
      id: reg.estudiante,
      nombre: estudianteMap[reg.estudiante] || reg.estudiante || 'Desconocido',
      estado: reg.estado,
      justificacion: reg.justificacion,
      observaciones: reg.observaciones
    }));
  } catch (e) {
    errorHistorial.value = 'Error al consultar historial de asistencia';
    estudiantesHistorial.value = [];
  }
  cargandoHistorial.value = false;
}
// Dado un string semana (Año-Wxx) y nombre día, obtiene la fecha real (aaaa-mm-dd) correspondiente
function fechaDeSemanaDia(semanaStr, dia) {
  // semanaStr formato YYYY-WXX (ej: 2025-W33), ISO-8601
  // El input week se basa en ISO 8601: semana 1 es la que contiene el primer jueves del año
  // Encontrar el lunes de la semana ISO
  const [year, weekStr] = semanaStr.split('-W');
  const week = parseInt(weekStr, 10);
  // Crear una fecha al 4 de enero para asegurar estar en la semana 1 o 2
  const jan4 = new Date(Number(year), 0, 4);
  // Obtener el día de la semana (0=domingo, 1=lunes, ...)
  const dayOfWeek = jan4.getDay() || 7; // domingo=7
  // El lunes de la semana 1 ISO del año
  const mondayOfWeek1 = new Date(jan4);
  mondayOfWeek1.setDate(jan4.getDate() - (dayOfWeek - 1));

  // Calcular el lunes de la semana seleccionada
  const mondayOfTargetWeek = new Date(mondayOfWeek1);
  mondayOfTargetWeek.setDate(mondayOfTargetWeek.getDate() + (week - 1) * 7);

  // day indices para sumar al lunes (0=lunes, 1=martes,...)
  const diasIdx = { 'LUNES': 0, 'MARTES': 1, 'MIÉRCOLES': 2, 'JUEVES': 3, 'VIERNES': 4 };
  const dayOffset = diasIdx[dia.toUpperCase()] || 0;
  const fecha = new Date(mondayOfTargetWeek);
  fecha.setDate(mondayOfTargetWeek.getDate() + dayOffset);
  return fecha.toISOString().slice(0, 10);
}
</script>

<style scoped>
table {
    min-width: 800px;
}
td {
    vertical-align: top;
}
@media (max-width: 640px) {
  .overflow-x-auto {
    -webkit-overflow-scrolling: touch;
    overflow-x: auto;
    display: block;
    width: 100vw;
    margin-left: -1rem;
    margin-right: -1rem;
  }
  table {
    display: block;
    white-space: nowrap;
    min-width: 600px;
  }
  th, td {
    min-width: 60px;
    padding-left: 0.5rem;
    padding-right: 0.5rem;
  }
}
@media (max-width: 640px) {
  thead {
    position: sticky;
    top: 0;
    z-index: 10;
  }
}
/* Asistencia info y modal conservan estilos útiles */
.asistencia-info {
  display: flex;
  flex-wrap: wrap;
  gap: 1.5rem;
  font-size: 1rem;
  background: #f1f5f9;
  border-radius: 0.5rem;
  padding: 0.75rem 1.25rem;
  margin-bottom: 1.5rem;
  border: 1.5px solid #e0e7ef;
}
.asistencia-table-container {
  width: 100%;
  overflow-x: auto;
  margin-bottom: 1.5rem;
}
.asistencia-table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  font-size: 0.95rem;
  box-shadow: 0 1px 4px 0 rgba(0,0,0,0.04);
}
.asistencia-table th, .asistencia-table td {
  border: 1px solid #e2e8f0;
  padding: 0.75rem 1rem;
  text-align: left;
}
.asistencia-table th {
  background: #f1f5f9;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 0.95rem;
}
.asistencia-table tr.bg-gray-50 {
  background: #f8fafc;
}
.asistencia-btn-gray {
  background: #bd2222;
  color: #fff;
  padding: 0.6rem 1.5rem;
  border-radius: 0.5rem;
  font-weight: 500;
  font-size: 1rem;
  margin-top: 0.5rem;
  transition: background 0.2s;
  border: none;
}
.asistencia-btn-gray:hover {
  background: #334155;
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
