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
            <div class="flex justify-end mb-2" v-if="horario.length > 0">
              <button @click="exportarHorarioPDF" class="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded shadow">
                Exportar a PDF
              </button>
            </div>
            <div v-if="nombreDocente" class="text-center mb-2 text-base text-blue-900 font-semibold">
              Horario del docente: {{ nombreDocente }}
            </div>
            <!-- Resumen de semana actual -->
            <div class="asistencia-info flex flex-col items-center gap-2 mb-3 bg-blue-50 border border-blue-200 rounded px-5 py-3">
              <span><b>Semana:</b> {{ semanaActualNumero }} - <b>Fecha:</b> {{ semanaActualLunes }} <b>al</b> {{ semanaActualViernes }}</span>
            </div>
            <div v-if="loading" class="text-center py-4">Cargando horario...</div>
            <div v-else-if="error" class="text-center text-red-500 py-4">{{ error }}</div>
            <!-- Mensaje visual si no hay horario asignado -->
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
                    <div v-for="(item, idx) in horarioPorDiaYHora[dia][hora]" :key="idx"
                      :class="[ 'mb-1 last:mb-0 bg-blue-50 border-l-4 border-blue-500 p-2 rounded', esDiaActual(dia) ? 'cursor-pointer hover:bg-blue-100' : 'opacity-60 cursor-not-allowed bg-gray-100' ]"
                      @click="esDiaActual(dia) && !asistenciaRegistradaPorBloque[item.bloque_horario.id] ? irARegistroAsistencia(item) : null">
                      <p class="font-medium text-sm text-blue-800">{{ item.asignatura.nombre }}</p>
                      <p class="text-xs text-gray-700">
                        {{ item.grado?.curso ? item.grado.curso : 'Sin curso' }}<span v-if="item.grado?.paralelo"> {{ item.grado.paralelo }}</span>
                      </p>
                      <p class="text-xs text-gray-500 mt-1">{{ formatHora(item.bloque_horario.hora_inicio) }} - {{ formatHora(item.bloque_horario.hora_fin) }}</p>
                      <!-- Solo el día actual: muestra mensaje y boton -->
                      <template v-if="esDiaActual(dia)">
                        <span v-if="!asistenciaRegistradaPorBloque[item.bloque_horario.id]" class="text-xs text-blue-700 font-semibold block mt-1">Tomar asistencia</span>
                        <span v-else class="text-xs text-green-700 font-semibold block mt-1">Ver asistencia registrada</span>
                      </template>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </template>
        </section>
      </div>
    </main>
  </div>
</template>

<script setup>
// Ruta del logo (debe estar en public/)
const logoUrl = '/logo_atahualpa.png';
import jsPDF from 'jspdf';
import autoTable from 'jspdf-autotable';

// Exportar horario a PDF usando jsPDF-autotable (genera la tabla desde los datos)
async function exportarHorarioPDF() {
  const doc = new jsPDF({ orientation: 'landscape', unit: 'pt', format: 'a4' });
  const pageWidth = doc.internal.pageSize.getWidth();
  let y = 40;

  // Cargar el logo y continuar con la generación del PDF
  const img = new window.Image();
  img.src = logoUrl;
  img.onload = () => {
    // Dibuja el logo en la esquina superior izquierda
    doc.addImage(img, 'PNG', 30, 20, 60, 60);
    // Título
    doc.setFontSize(16);
    doc.text('Horario del docente: ' + (nombreDocente.value || ''), pageWidth / 2, y, { align: 'center' });
    y += 30;
    

    // Cabecera de la tabla
    const head = [
      ['Hora', ...dias.map(formatDia)]
    ];

    // Filas de la tabla
    const rows = horasUnicas.value.map(hora => {
      const fila = [formatHora(hora)];
      dias.forEach(dia => {
        const items = horarioPorDiaYHora.value[dia][hora];
        if (!items || items.length === 0) {
          fila.push('');
        } else {
          fila.push(items.map(item => {
            let txt = `${item.asignatura.nombre}\n`;
            txt += `${item.grado?.curso ? item.grado.curso : 'Sin curso'}`;
            if (item.grado?.paralelo) txt += ` ${item.grado.paralelo}`;
            txt += `\n${formatHora(item.bloque_horario.hora_inicio)} - ${formatHora(item.bloque_horario.hora_fin)}`;
            return txt;
          }).join('\n---\n'));
        }
      });
      return fila;
    });

    // Genera la tabla con autotable
    autoTable(doc, {
      head,
      body: rows,
      startY: y + 10,
      styles: {
        fontSize: 10,
        cellPadding: 4,
        overflow: 'linebreak',
        valign: 'middle',
      },
      headStyles: {
        fillColor: [41, 128, 185],
        textColor: 255,
        fontStyle: 'bold',
        halign: 'center',
      },
      bodyStyles: {
        halign: 'center',
        textColor: 30,
      },
      columnStyles: {
        0: { halign: 'center', cellWidth: 60 },
      },
      theme: 'grid',
      didDrawPage: function (data) {
        // Opcional: puedes agregar un footer o encabezado por página aquí
      }
    });
    doc.save('mi_horario.pdf');
  };
  img.onerror = () => {
    alert('No se pudo cargar el logo. El PDF se generará sin logo.');
    // Título
    doc.setFontSize(16);
    doc.text('Horario del docente: ' + (nombreDocente.value || ''), pageWidth / 2, y, { align: 'center' });
    y += 20;
    doc.setFontSize(12);
    doc.text(`Semana: ${semanaActualNumero.value} - Fecha: ${semanaActualLunes.value} al ${semanaActualViernes.value}`, pageWidth / 2, y, { align: 'center' });
    y += 20;

    // Cabecera de la tabla
    const head = [
      ['Hora', ...dias.map(formatDia)]
    ];

    // Filas de la tabla
    const rows = horasUnicas.value.map(hora => {
      const fila = [formatHora(hora)];
      dias.forEach(dia => {
        const items = horarioPorDiaYHora.value[dia][hora];
        if (!items || items.length === 0) {
          fila.push('');
        } else {
          fila.push(items.map(item => {
            let txt = `${item.asignatura.nombre}\n`;
            txt += `${item.grado?.curso ? item.grado.curso : 'Sin curso'}`;
            if (item.grado?.paralelo) txt += ` ${item.grado.paralelo}`;
            txt += `\n${formatHora(item.bloque_horario.hora_inicio)} - ${formatHora(item.bloque_horario.hora_fin)}`;
            return txt;
          }).join('\n---\n'));
        }
      });
      return fila;
    });

    // Genera la tabla con autotable
    autoTable(doc, {
      head,
      body: rows,
      startY: y + 10,
      styles: {
        fontSize: 10,
        cellPadding: 4,
        overflow: 'linebreak',
        valign: 'middle',
      },
      headStyles: {
        fillColor: [41, 128, 185],
        textColor: 255,
        fontStyle: 'bold',
        halign: 'center',
      },
      bodyStyles: {
        halign: 'center',
        textColor: 30,
      },
      columnStyles: {
        0: { halign: 'center', cellWidth: 60 },
      },
      theme: 'grid',
      didDrawPage: function (data) {
        // Opcional: puedes agregar un footer o encabezado por página aquí
      }
    });
    doc.save('mi_horario.pdf');
  };
}
import { ref, onMounted, computed } from 'vue';
import { useRouter } from 'vue-router';
import horarioService from '../services/horariosService';
import SideBarView from '../components/SideBarView.vue';
import { useUserStore } from '../stores/userStore';
import docenteService from '../services/docentes';
import asistenciaService from '../services/asistenciaService';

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

async function consultarAsistenciaDiaActual() {
  // Consulta si ya se registró asistencia para cada bloque del día actual
  // Actualiza asistenciaRegistradaPorBloque[bloqueId] = true/false
  asistenciaRegistradaPorBloque.value = {};

  // Solo para bloques del día actual
  const hoyDia = dias.find(dia => esDiaActual(dia));
  if (!hoyDia) return;
  // Para cada bloque del día actual
  const bloquesHoy = horarioPorDiaYHora.value[hoyDia];
  for (const hora in bloquesHoy) {
    for (const item of bloquesHoy[hora]) {
      // Consulta al backend si existe asistencia registrada
      try {
        const fechaToday = fechaDeSemanaDiaActual(hoyDia);
        const params = {
          bloque_horario: item.bloque_horario.id,
          asignatura: item.asignatura.id,
          fecha: fechaToday,
          docente: userStore.id
        };
        // Se usa asistenciaService.list (igual que en HistorialAsistenciaView.vue)
        const resp = await asistenciaService.list(params);
        // Puede venir en "data" o "data.results"
        const registros = Array.isArray(resp.data) ? resp.data : (resp.data?.results || []);
        asistenciaRegistradaPorBloque.value[item.bloque_horario.id] = registros.length > 0;
      } catch {
        asistenciaRegistradaPorBloque.value[item.bloque_horario.id] = false;
      }
    }
  }
}

const asistenciaRegistradaPorBloque = ref({});

onMounted(async () => {
  loading.value = true;
  error.value = '';
  try {
    const resp = await horarioService.getMiHorarioDocente();
    horario.value = resp?.horario || [];
    if (
      userStore.docente_primer_nombre && userStore.docente_apellido_paterno
    ) {
      nombreDocente.value = `${userStore.docente_primer_nombre} ${userStore.docente_apellido_paterno}`.trim();
    } else {
      nombreDocente.value = 'Docente no identificado';
    }
    await consultarAsistenciaDiaActual();
  } catch (e) {
    error.value = e?.response?.data?.error || 'Error al cargar el horario';
  }
  loading.value = false;
});

// Chequear cada minuto si cambió el día y recargar encabezado
setInterval(() => {
  calcularIntervaloSemana();
  consultarAsistenciaDiaActual();
}, 60000);

// Días de la semana en orden (en mayúsculas para formato)
const dias = [
  'LUNES',
  'MARTES',
  'MIÉRCOLES',
  'JUEVES',
  'VIERNES',
];

// Cálculo del número de semana actual y fechas de lunes-viernes
const semanaActualNumero = ref('');
const semanaActualYear = ref('');
const semanaActualLunes = ref('');
const semanaActualViernes = ref('');

// Obtiene la fecha ISO (yyyy-mm-dd) para un día de la semana actual
function fechaDeSemanaDiaActual(dia) {
  // Basado en semana ISO actual
  const hoy = new Date();
  const year = hoy.getFullYear();
  const week = getWeek(hoy);
  // Calcular lunes
  const d = new Date(hoy);
  const dayNum = d.getDay() === 0 ? 7 : d.getDay(); // lunes=1
  const lunes = new Date(d);
  lunes.setDate(d.getDate() - (dayNum - 1));
  // Map dias index
  const diasIdx = { 'LUNES': 0, 'MARTES': 1, 'MIÉRCOLES': 2, 'JUEVES': 3, 'VIERNES': 4 };
  const offset = diasIdx[dia.toUpperCase()] || 0;
  const fecha = new Date(lunes);
  fecha.setDate(lunes.getDate() + offset);
  return fecha.toISOString().slice(0, 10);
}

// Retorna true si el día corresponde a la fecha actual
function esDiaActual(dia) {
  const hoyISO = new Date().toISOString().slice(0, 10);
  return fechaDeSemanaDiaActual(dia) === hoyISO;
}

function getWeek(date) {
  // Semana ISO-8601
  const d = new Date(Date.UTC(date.getFullYear(), date.getMonth(), date.getDate()));
  const dayNum = d.getUTCDay() || 7;
  d.setUTCDate(d.getUTCDate() + 4 - dayNum);
  const yearStart = new Date(Date.UTC(d.getUTCFullYear(),0,1));
  const weekNum = Math.ceil((((d - yearStart) / 86400000) + 1) / 7);
  return weekNum;
}

function pad0(n) { return n.toString().padStart(2, '0'); }

function formatoFechaCorta(fechaStr) {
  // "YYYY-MM-DD" => "DD/MM/YYYY"
  const [y, m, d] = fechaStr.split('-');
  return `${d}/${m}/${y}`;
}

function calcularIntervaloSemana() {
  let hoy = new Date();
  // Asegurarse que sea en UTC, semana ISO
  const year = hoy.getFullYear();
  const week = getWeek(hoy);
  semanaActualNumero.value = week;
  semanaActualYear.value = year;
  // Lunes de esta semana ISO-8601
  const dayNum = hoy.getDay() === 0 ? 7 : hoy.getDay(); // lunes=1...domingo=7
  const lunes = new Date(hoy);
  lunes.setDate(hoy.getDate() - (dayNum - 1));
  // Viernes= lunes + 4
  const viernes = new Date(lunes);
  viernes.setDate(lunes.getDate() + 4);
  // Formato ISO corto
  semanaActualLunes.value = formatoFechaCorta(lunes.toISOString().slice(0,10));
  semanaActualViernes.value = formatoFechaCorta(viernes.toISOString().slice(0,10));
}

calcularIntervaloSemana();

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

