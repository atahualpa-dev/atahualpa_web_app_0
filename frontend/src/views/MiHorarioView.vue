<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center">
    <div>
      <SideBarView />
    </div>
    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
      <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-4xl max-h-[90vh] overflow-y-auto mt-4">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
          <h2 class="text-lg font-semibold text-gray-800 text-center w-full">Mi Horario</h2>
        </div>
        <section class="px-4 py-2 overflow-x-auto md:overflow-x-hidden">
          <div v-if="nombreDocente" class="text-center mb-2 text-base text-blue-900 font-semibold">
            Horario del docente: {{ nombreDocente }}
          </div>
          <div v-if="loading" class="text-center py-4">Cargando horario...</div>
          <div v-else-if="error" class="text-center text-red-500 py-4">{{ error }}</div>
          <div v-else-if="horario.length === 0" class="text-center py-4">No tienes horario asignado para el periodo lectivo actual.</div>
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
                    @click="irARegistroAsistencia(item)">
                    <p class="font-medium text-sm text-blue-800">{{ item.asignatura.nombre }}</p>
                    <p class="text-xs text-gray-700">
                      {{ item.grado?.curso ? item.grado.curso : 'Sin curso' }}<span v-if="item.grado?.paralelo"> {{ item.grado.paralelo }}</span>
                    </p>
                    <!--<p class="text-sm text-blue-600">{{ item.docente?.primer_nombre }} {{ item.docente?.apellido_paterno }}</p>-->
                    <!--<pre class="text-xs text-gray-400">{{ JSON.stringify(item, null, 2) }}</pre>-->
                    <p class="text-xs text-gray-500 mt-1">{{ formatHora(item.bloque_horario.hora_inicio) }} - {{ formatHora(item.bloque_horario.hora_fin) }}</p>
                    <span class="text-xs text-blue-700 font-semibold block mt-1">Tomar asistencia</span>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </section>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import { useRouter } from 'vue-router';
import horarioService from '../services/horariosService';
import SideBarView from '../components/SideBarView.vue';
import { useUserStore } from '../stores/userStore';
import docenteService from '../services/docentes';

const router = useRouter();
const horario = ref([]);
const loading = ref(true);
const error = ref('');

// Obtener nombre real del docente autenticado
const userStore = useUserStore();
const nombreDocente = ref('');

function irARegistroAsistencia(item) {
  router.push({
    name: 'asistencia',
    query: {
      asignatura_id: item.asignatura.id,
      bloque_id: item.bloque_horario.id
    }
  });
}

onMounted(async () => {
  loading.value = true;
  error.value = '';
  try {
    const resp = await horarioService.getMiHorarioDocente();
    horario.value = resp?.horario || [];
    // Tomar el nombre directamente desde userStore.user
    // Ahora los campos están directamente en el store
    if (
      userStore.docente_primer_nombre &&
      userStore.docente_apellido_paterno
    ) {
      nombreDocente.value = `${userStore.docente_primer_nombre} ${userStore.docente_apellido_paterno}`.trim();
    } else {
      nombreDocente.value = 'Docente no identificado';
    }
  } catch (e) {
    error.value = e?.response?.data?.error || 'Error al cargar el horario';
  }
  loading.value = false;
});

// Días de la semana en orden (en mayúsculas para formato)
const dias = [
  'LUNES',
  'MARTES',
  'MIÉRCOLES',
  'JUEVES',
  'VIERNES',
];

const formatDia = (dia) => {
  const diasMap = {
    'LUNES': 'Lunes',
    'MARTES': 'Martes',
    'MIÉRCOLES': 'Miércoles',
    'JUEVES': 'Jueves',
    'VIERNES': 'Viernes'
  };
  return diasMap[dia] || dia;
};

const formatHora = (hora) => {
  // Si es rango, muestra solo la hora inicio, si es hora simple, muestra tal cual
  if (!hora) return '';
  if (hora.includes('-')) {
    return hora.split('-')[0].trim().slice(0,5);
  }
  return hora.slice(0,5);
};

// Agrupar por hora y día
const horasUnicas = computed(() => {
  const set = new Set();
  horario.value.forEach(item => {
    set.add(item.bloque_horario.hora_inicio);
  });
  // Ordenar por hora de inicio
  return Array.from(set).sort();
});

const horarioPorDiaYHora = computed(() => {
  // Estructura: { dia: { hora: [items] } }
  const result = {};
  dias.forEach(dia => {
    result[dia] = {};
    horasUnicas.value.forEach(hora => {
      result[dia][hora] = [];
    });
  });
  horario.value.forEach(item => {
    const dia = item.bloque_horario.dia?.toUpperCase();
    const hora = item.bloque_horario.hora_inicio;
    if (result[dia] && result[dia][hora]) {
      result[dia][hora].push(item);
    }
  });
  return result;
});

// Eliminado segundo onMounted duplicado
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
</style>

