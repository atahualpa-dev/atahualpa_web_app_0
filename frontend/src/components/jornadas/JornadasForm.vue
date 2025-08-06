<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg w-full max-w-lg p-8 relative overflow-y-auto"
      style="max-height: 90vh; display: flex; flex-direction: column;">
      <button class="absolute top-4 right-4 text-gray-400 hover:text-gray-600 text-xl" @click="$emit('close')"
        title="Cerrar">×</button>
      <h2 class="text-xl font-bold mb-6">{{ props.jornada && props.jornada.id ? 'Editar' : 'Nueva' }} Jornada</h2>
      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'"
          class="mb-2 px-4 py-2 rounded text-center font-semibold">
          {{ mensaje }}
        </div>
        <div>
          <label class="block font-semibold">Nombre*</label>
          <input v-model="nombre" required maxlength="60" class="w-full border rounded px-2 py-1"
            :class="{ 'border-red-500': errorNombre }" @blur="validarNombre" />
          <p v-if="errorNombre" class="text-xs text-red-600 mt-1">El nombre es obligatorio.</p>
        </div>
        <div>
          <label class="block font-semibold">Categoría:*</label>
          <select class="w-full border rounded px-2 py-1 mt-1" v-model="categoria" required value="0">
            <option value="0">Seleccione una categoría</option>
            <option value="MATUTINA">MATUTINA</option>
            <option value="VESPERTINA">VESPERTINA</option>
          </select>
        </div>
        <div>
          <label class="block font-semibold mb-2">Bloques horarios</label>
          <div v-for="(bloque, i) in bloquesHorarios" 
               :key="bloque.index"
               class="flex flex-col md:grid md:grid-cols-5 gap-2 w-full py-1">
            <span class="text-sm flex items-center justify-start gap-3 md:gap-0.5 md:justify-evenly font-medium bg-gray-200 px-2 rounded-md text-gray-700">
              <button class="text-red-500 text-lg hover:text-red-700 font-semibold" @click.prevent="deleteBloqueHorario(bloque.index)">&times;</button>
              {{ i+1 }}
            </span>
            <input required type="time" v-model="bloque.hora_inicio" @input="validarBloque(bloque)" class="md:col-span-2 mx-auto w-full border-2 py-0.5 px-1 text-gray-600 text-sm rounded"/>
            <input required type="time" v-model="bloque.hora_fin" @input="validarBloque(bloque)" class="md:col-span-2 mx-auto w-full border-2 py-0.5 px-1 text-gray-600 text-sm rounded"/>
          </div>
          <button type="button" class="base-button py-1 px-3 mt-2 text-white" @click.prevent="createBloqueHorario">+</button>
        </div>
        <div v-if="errorBloques" class="text-xs text-red-600 mt-2">{{ errorBloques }}</div>
        <div>
          <label class="block font-semibold">Hora de inicio*</label>
          <input :value="getFirstHoraInicio" readonly type="time" required class="w-full border rounded px-2 py-1"/>
        </div>
        <div>
          <label class="block font-semibold">Hora de finalización*</label>
          <input :value="getLastHoraFin" readonly type="time" required class="w-full border rounded px-2 py-1"/>
        </div>
        <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>
        <div class="flex gap-2 justify-end mt-6">
          <button type="button" @click="$emit('close')"
            class="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition">Cancelar</button>
          <button type="submit"
            :disabled="isSaveButtonDisabled"
            class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition focus:outline focus:ring-2 focus:ring-blue-400 disabled:opacity-60 disabled:cursor-not-allowed flex items-center gap-2">
            <span v-if="loading" class="loader mr-2"></span>
            Guardar
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import jornadaService from '../../services/jornadaService';

const props = defineProps({
  jornada: {
    type: Object,
    default: null
  }
});
const emit = defineEmits(['saved', 'close']);

const nombre = ref('');
const hora_inicio = ref('');
const hora_fin = ref('');
const activo = ref(true);
const errorNombre = ref(false);
const errorApi = ref('');
const errorBloques = ref('');
const loading = ref(false);
const mensaje = ref('');
const exito = ref(true);
const bloquesHorarios = ref([]);
const indexBloque = ref(0);
const categoria = ref(null);

onMounted( () =>{
  if(props.jornada && props.jornada.id) {
    nombre.value = props.jornada.nombre;
    hora_inicio.value = props.jornada.hora_inicio;
    hora_fin.value = props.jornada.hora_fin;
    activo.value = props.jornada.activo;
    if (props.jornada.bloques_horarios_detalle) {
      bloquesHorarios.value = props.jornada.bloques_horarios_detalle.map(bh => {
      const bloque = {
        index: indexBloque.value,
        id: bh.id,
        hora_inicio: bh.hora_inicio,
        hora_fin: bh.hora_fin
      }
      indexBloque.value++;
      return bloque
    });
    }
    categoria.value = props.jornada.categoria
  }
})

function validarNombre() {
  errorNombre.value = !nombre.value.trim();
}

function validarBloques() {
  return bloquesHorarios.value.length === 0 || 
         bloquesHorarios.value.some(bh => !bh.hora_inicio || !bh.hora_fin);
}

const isSaveButtonDisabled = computed(() => {
  return nombre.value.trim() === '' || categoria.value === '0'|| validarBloques();
});

const getFirstHoraInicio = computed(() => {
  if (bloquesHorarios.value.length === 0) return '';
  const ordenados = getBloquesOrdenados();
  return ordenados[0].hora_inicio;
});

const getLastHoraFin = computed(() => {
  if (bloquesHorarios.value.length === 0) return '';
  const ordenados = getBloquesOrdenados();
  return ordenados[ordenados.length - 1].hora_fin;
});

const handleSubmit = async () => {
  validarNombre();
  if (errorNombre.value || bloquesHorarios.value.length === 0) return;
  loading.value = true;
  errorApi.value = '';
  try {
    const data = {
      nombre: nombre.value,
      hora_inicio: getFirstHoraInicio.value,
      hora_fin: getLastHoraFin.value,
      activo: activo.value,
      categoria: categoria.value
    };
    if (props.jornada && props.jornada.id) {
      const resultUpdate = await jornadaService.updateJornada(props.jornada.id, data);
      if (!resultUpdate.success) throw new Error(resultUpdate.message);
      if (bloquesHorarios.value.length > 0){
        const horarios = prepareBloques(props.jornada.id);
        await jornadaService.setBloquesHorariosJornadas(props.jornada.id, horarios);
      }
      mensaje.value = 'Jornada actualizada correctamente.';
    } else {
      const resultCreate = await jornadaService.createJornada(data);
      if (resultCreate.success && bloquesHorarios.value.length > 0) {
        const jornada = resultCreate.jornada;
        const horarios = prepareBloques(jornada.id);
        await jornadaService.setBloquesHorariosJornadas(jornada.id, horarios);
      }
      mensaje.value = 'Jornada creada correctamente.';
    }
    exito.value = true;
    emit('saved');
    setTimeout(() => {
      mensaje.value = '';
      emit('close');
    }, 1200);
  } catch (e) {
    errorApi.value = e?.response?.data?.error || e?.message || 'Ocurrió un error al guardar la jornada.';
    mensaje.value = errorApi.value;
    exito.value = false;
    setTimeout(() => mensaje.value = '', 2500);
  } finally {
    loading.value = false;
  }
};

const createBloqueHorario = () => {
  limpiarBloquesVacios();
  indexBloque.value++;
  bloquesHorarios.value.push({
    index: indexBloque.value,
    id: null,
    hora_inicio: '',
    hora_fin: '',
  });
};

const deleteBloqueHorario = (index) => {
  bloquesHorarios.value = bloquesHorarios.value.filter(bh => bh.index !== index);
};

const convertirHoraAMinutos = (hora) => {
  if (!hora) return 0;
  const [horas, minutos] = hora.split(':').map(Number);
  return horas * 60 + minutos;
};

const getBloquesOrdenados = () => {
  return [...bloquesHorarios.value].sort((a, b) => {
    return convertirHoraAMinutos(a.hora_inicio) - convertirHoraAMinutos(b.hora_inicio);
  });
};

const limpiarBloquesVacios = () => {
  bloquesHorarios.value = bloquesHorarios.value.filter(bh => bh.hora_inicio && bh.hora_fin);
};

const validarBloque = (bloque) => {
  if (!bloque.hora_inicio || !bloque.hora_fin) return;
  const inicio = convertirHoraAMinutos(bloque.hora_inicio);
  const fin = convertirHoraAMinutos(bloque.hora_fin);
  if (fin <= inicio) {
    errorBloques.value = 'La hora de finalización debe ser posterior a la de inicio';
    setTimeout(() => errorBloques.value = '', 2500);
    return;
  }
  bloquesHorarios.value = getBloquesOrdenados();
};

function prepareBloques(jornadaId) {
  const dias = ['LUNES', 'MARTES', 'MIÉRCOLES', 'JUEVES', 'VIERNES'];
  return bloquesHorarios.value.flatMap(bloque => {
    return dias.map(dia => ({
      id: bloque.id,
      jornada: jornadaId,
      dia,
      hora_inicio: bloque.hora_inicio,
      hora_fin: bloque.hora_fin,
      activo: true
    }));
  });
}
</script>

<style scoped>
.loader {
  border: 2px solid #f3f3f3;
  border-top: 2px solid #3498db;
  border-radius: 50%;
  width: 16px;
  height: 16px;
  animation: spin 1s linear infinite;
  display: inline-block;
}

@keyframes spin {
  0% {
    transform: rotate(0deg);
  }
  100% {
    transform: rotate(360deg);
  }
}
</style>