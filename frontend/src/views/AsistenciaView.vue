<template>
  <div>
      <SideBarView />
    </div>
  <div class="asistencia-main-container asistencia-main-centered">
    <h2 class="asistencia-h2">Registro de asistencia</h2>
    <div v-if="loading" class="flex justify-center items-center py-8">
      <span class="loader"></span>
      <span class="ml-2 text-gray-500">Cargando...</span>
    </div>
    <div v-else-if="error" class="text-center text-red-500 py-4">{{ error }}</div>
    <div v-else>
      <div class="asistencia-info mb-4">
        <span><strong>Asignatura:</strong> {{ asignatura?.nombre }}</span>
        <span><strong>Bloque:</strong> {{ bloqueHorario?.dia }} {{ bloqueHorario?.hora_inicio }} - {{ bloqueHorario?.hora_fin }}</span>
        <span><strong>Fecha:</strong> {{ fechaActual }}</span>
      </div>
      <div v-if="modoVer">
        <div class="mb-4 font-semibold">Visualización de asistencia registrada:</div>
        <div class="asistencia-table-container">
          <table class="asistencia-table">
            <thead>
              <tr>
                <th>Estudiante</th>
                <th>Estado</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(est, idx) in estudiantes" :key="est.id" :class="{'bg-gray-50': idx % 2 === 0}">
                <td>{{ est.primer_nombre }} {{ est.apellido_paterno }}</td>
                <td>
                  <select v-model="asistencia[est.id]" class="asistencia-select" disabled>
                    <option value="presente">Presente</option>
                    <option value="ausente">Ausente</option>
                    <option value="atraso">Atraso</option>
                  </select>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
        <button @click="cerrarVer" class="asistencia-btn-gray">Cerrar</button>
      </div>
      <div v-else-if="asistenciaRegistrada && !modoEdicion">
        <div class="text-green-700 font-semibold mb-4">La asistencia ya ha sido registrada para este bloque, asignatura y fecha.</div>
        <button @click="verAsistencia" class="asistencia-btn-blue">Ver Asistencia</button>
      </div>
      <div v-else>
        <form @submit.prevent="enviarAsistencia">
          <div class="asistencia-table-container">
            <table class="asistencia-table">
              <thead>
                <tr>
                  <th>Estudiante</th>
                  <th>Estado</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(est, idx) in estudiantes" :key="est.id" :class="{'bg-gray-50': idx % 2 === 0}">
                  <td>{{ est.primer_nombre }} {{ est.apellido_paterno }}</td>
                  <td>
                    <select v-model="asistencia[est.id]" class="asistencia-select">
                      <option value="presente">Presente</option>
                      <option value="ausente">Ausente</option>
                      <option value="atraso">Atraso</option>
                    </select>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <button type="submit" class="asistencia-btn-blue">
            Registrar Asistencia
          </button>
        </form>
      </div>
      <div v-if="success" class="text-green-600 mt-4">¡Asistencia registrada correctamente!</div>
    </div>
  </div>
</template>

<style scoped>
.asistencia-main-container {
  width: 100%;
  max-width: 900px;
  margin: 2rem 0 20% 10%;
  background: #fff;
  border-radius: 1rem;
  box-shadow: 0 2px 16px 0 rgba(0,0,0,0.08);
  padding: 2rem 1.5rem 2.5rem 1.5rem;
}
.asistencia-main-centered {
  /* Sidebar ocupa 25% (md:w-3/12) en md y 20% (lg:w-1/5) en lg */
  margin-left: 0;
}
@media (min-width: 768px) {
  .asistencia-main-centered {
    margin-left: 20%;
  }
}
@media (min-width: 1024px) {
  .asistencia-main-centered {
    margin-left: 25%;
  }
}
.asistencia-h2 {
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
.asistencia-select {
  border: 1.5px solid #cbd5e1;
  border-radius: 0.375rem;
  padding: 0.35rem 0.75rem;
  font-size: 1rem;
  background: #f9fafb;
  outline: none;
  min-width: 120px;
}
.asistencia-btn-blue {
  background: #0369a1;
  color: #fff;
  padding: 0.6rem 1.5rem;
  border-radius: 0.5rem;
  font-weight: 500;
  font-size: 1rem;
  margin-top: 0.5rem;
  transition: background 0.2s;
  border: none;
}
.asistencia-btn-blue:hover {
  background: #0ea5e9;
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
@media (max-width: 640px) {
  .asistencia-main-container {
    padding: 1rem 0.25rem 1.5rem 0.25rem;
    border-radius: 0.5rem;
  }
  .asistencia-h2 {
    font-size: 1rem;
    padding: 0.5rem 0.5rem;
  }
  .asistencia-info {
    font-size: 0.95rem;
    gap: 0.5rem;
    padding: 0.5rem 0.5rem;
  }
  .asistencia-table th, .asistencia-table td {
    padding: 0.5rem 0.5rem;
    font-size: 0.9rem;
  }
  .asistencia-select {
    min-width: 90px;
    font-size: 0.95rem;
  }
}
</style>

<script setup>
import { ref, onMounted } from 'vue';
import SideBarView from '../components/SideBarView.vue';
import { useRoute } from 'vue-router';
import asistenciaService from '../services/asistenciaService';
import gradoService from '../services/gradoService';
import asignaturaService from '../services/asignaturaService';
import bloquesService from '../services/bloquesService';
import horariosService from '../services/horariosService';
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

const getFechaLocal = () => {
  const hoy = new Date();
  const year = hoy.getFullYear();
  const month = String(hoy.getMonth() + 1).padStart(2, '0');
  const day = String(hoy.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
};
const fechaActual = getFechaLocal();

const asignaturaId = route.query.asignatura_id;
const bloqueId = route.query.bloque_id;

const asistenciaRegistrada = ref(false);
const modoEdicion = ref(false);
const modoVer = ref(false);
let registrosExistentes = ref([]);

const cargarAsistenciaExistente = async () => {
  try {
    const params = {
      asignatura: asignaturaId,
      bloque_horario: bloqueId,
      fecha: fechaActual,
      docente: userStore.id
    };
    const resp = await asistenciaService.list(params);
    const registros = Array.isArray(resp.data) ? resp.data : (resp.data.results || []);
    if (registros.length > 0) {
      asistenciaRegistrada.value = true;
      registrosExistentes.value = registros;
      registros.forEach(reg => {
        asistencia.value[reg.estudiante] = reg.estado;
      });
    } else {
      asistenciaRegistrada.value = false;
      registrosExistentes.value = [];
    }
  } catch (e) {
    error.value = 'Error al consultar asistencia existente';
  }
};

const verAsistencia = () => {
  modoVer.value = true;
};

const cerrarVer = () => {
  modoVer.value = false;
};

onMounted(async () => {
  loading.value = true;
  error.value = '';
  try {
    const asigResp = await asignaturaService.getAsignaturaById(asignaturaId);
    asignatura.value = asigResp;
    const bloqueResp = await bloquesService.retrieve(bloqueId);
    bloqueHorario.value = bloqueResp.data;

    const horarioResp = await horariosService.getMiHorarioDocente();
    const horarioDocente = horarioResp?.horario || [];

    const horarioActual = horarioDocente.find(h => 
      h.asignatura.id == asignaturaId && h.bloque_horario.id == bloqueId
    );

    if (!horarioActual || !horarioActual.grado) {
      throw new Error('No se pudo encontrar el grado para este horario.');
    }

    const gradoId = horarioActual.grado.id;
    const gradoResp = await gradoService.getGradoById(gradoId);

    if (!gradoResp || !gradoResp.estudiantes_detalle) {
      throw new Error('No se pudieron cargar los estudiantes para este grado.');
    }

    estudiantes.value = gradoResp.estudiantes_detalle.map(detalle => detalle.estudiante);

    estudiantes.value.forEach(est => {
      asistencia.value[est.id] = 'presente';
    });

    await cargarAsistenciaExistente();
  } catch (e) {
    error.value = e?.message || e?.response?.data?.error || 'Error al cargar los datos de asistencia';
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

    for (const reg of registros) {
      // Se busca si ya existe un registro para evitar duplicados
      const existente = registrosExistentes.value.find(r => r.estudiante === reg.estudiante);
      if (existente) {
        // Si el estado no ha cambiado, no se hace nada
        if (existente.estado === reg.estado) continue;
        // Si cambió, se actualiza
        await asistenciaService.update(existente.id, { ...existente, estado: reg.estado });
      } else {
        // Si no existe, se crea
        await asistenciaService.create(reg);
      }
    }

    success.value = true;
    setTimeout(async () => {
        await cargarAsistenciaExistente();
        success.value = false; // Opcional: ocultar mensaje de éxito
    }, 2000);

  } catch (e) {
    error.value = e?.response?.data?.error || 'Error al registrar la asistencia';
  }
};
</script>
