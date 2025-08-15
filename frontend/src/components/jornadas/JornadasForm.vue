<template>
  <div class="fixed inset-0 bg-gray-900 bg-opacity-50 flex items-center justify-center z-50 p-4">
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
      <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-4 sm:px-6 py-3 sm:py-4 flex justify-between items-center">
        <h3 class="text-base sm:text-lg font-semibold">{{ props.jornada?.id ? 'Editar Jornada' : 'Nueva Jornada' }}</h3>
        <button @click="$emit('close')" class="text-gray-500 hover:text-gray-700 text-2xl leading-none">&times;</button>
      </div>
      
      <div v-if="mensaje" :class="exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="px-4 sm:px-6 py-2 text-center font-semibold text-sm sm:text-base">
        {{ mensaje }}
      </div>
      
      <form class="space-y-4 p-4 sm:p-6" @submit.prevent="handleSubmit" @keydown.enter.prevent>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium obligatorio">Nombre</label>
            <input 
              v-model="nombre" 
              required 
              class="base-input w-full" 
              :class="{'border-red-500': errorNombre}" 
              @blur="validarNombre" 
              maxlength="60" 
            />
            <p v-if="errorNombre" class="text-xs text-red-600 mt-1">El nombre es obligatorio.</p>
          </div>
          
          <div>
            <label class="block text-sm font-medium obligatorio">Categoría</label>
            <select v-model="categoria" class="base-input w-full" required :disabled="blockBloquesHorarios">
              <option disabled value="0">Seleccione una categoría</option>
              <option value="MATUTINA">MATUTINA</option>
              <option value="VESPERTINA">VESPERTINA</option>
            </select>
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium obligatorio">Bloques horarios</label>
          <div class="space-y-2 mt-2">
            <div v-for="(bloque, i) in bloquesHorarios" 
                 :key="bloque.index"
                 class="flex flex-col sm:flex-row items-center gap-2 bg-gray-50 p-2 rounded-lg">
              <span class="text-sm font-medium text-gray-700 w-6 text-center">{{ i+1 }}</span>
              <input 
                type="time" 
                v-model="bloque.hora_inicio" 
                @input="validarBloque(bloque)" 
                class="base-input w-full sm:flex-1 py-1 text-sm"
                required
                :disabled="blockBloquesHorarios"
              />
              <span class="text-gray-500 hidden sm:inline">a</span>
              <input 
                type="time" 
                v-model="bloque.hora_fin" 
                @input="validarBloque(bloque)" 
                class="base-input w-full sm:flex-1 py-1 text-sm"
                required
                :disabled="blockBloquesHorarios"
              />
              <button 
                type="button" 
                class="text-red-500 hover:text-red-700 p-1 ml-auto sm:ml-0"
                @click.prevent="deleteBloqueHorario(bloque.index)"
                :disabled="blockBloquesHorarios"
              >
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                  <path fill-rule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clip-rule="evenodd" />
                </svg>
              </button>
            </div>
          </div>
          <button 
            type="button" 
            class="base-button py-1 px-3 mt-2 bg-blue-600 text-white text-sm flex items-center gap-1 w-full sm:w-auto justify-center"
            @click.prevent="createBloqueHorario"
            :disabled="blockBloquesHorarios"
          >
            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M10 5a1 1 0 011 1v3h3a1 1 0 110 2h-3v3a1 1 0 11-2 0v-3H6a1 1 0 110-2h3V6a1 1 0 011-1z" clip-rule="evenodd" />
            </svg>
            Agregar bloque
          </button>
          <p v-if="errorBloques" class="text-xs text-red-600 mt-1">{{ errorBloques }}</p>

          <p class="text-xs font-semibold text-amber-600 mt-3">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-amber-600" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l6.516 11.59c.75 1.334-.213 2.99-1.742 2.99H3.483c-1.53 0-2.493-1.656-1.743-2.99l6.517-11.59zM11 14a1 1 0 11-2 0 1 1 0 012 0zm-1-7a1 1 0 00-1 1v3a1 1 0 102 0V8a1 1 0 00-1-1z" clip-rule="evenodd" />
            </svg>
            Advertencia:
            <span class="text-amber-600 font-normal">
            Una vez que existan horarios escolares generados en el sistema, no será posible cambiar los bloques horarios en el modo edición. <br>
            Verifica y confirma que las horas sean correctas antes de guardar.
          </span>
          </p>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 mt-4">
          <div>
            <label class="block text-sm font-medium">Hora de inicio</label>
            <input 
              :value="getFirstHoraInicio" 
              readonly 
              type="time" 
              class="base-input w-full bg-gray-100" 
            />
          </div>
          
          <div>
            <label class="block text-sm font-medium">Hora de finalización</label>
            <input 
              :value="getLastHoraFin" 
              readonly 
              type="time" 
              class="base-input w-full bg-gray-100" 
            />
          </div>
        </div>

        <div v-if="errorApi" class="text-xs text-red-600 mt-2">{{ errorApi }}</div>

        <div class="flex flex-col sm:flex-row justify-end gap-2 pt-4">
          <button 
            type="button" 
            class="base-button py-2 sm:py-1 px-3 bg-red-500 text-white hover:bg-red-600 order-2 sm:order-1" 
            @click="$emit('close')"
          >
            Cancelar
          </button>
          <button 
            type="submit"
            :disabled="isSaveButtonDisabled"
            class="base-button py-2 sm:py-1 px-3 bg-blue-600 text-white flex items-center gap-2 justify-center order-1 sm:order-2"
            :class="{'opacity-60 cursor-not-allowed': loading}"
          >
            <span v-if="loading" class="loader mr-2"></span>
            {{ props.jornada?.id ? 'Guardar Cambios' : 'Guardar' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import jornadaService from '../../services/jornadaService';
import horarioService from '../../services/horariosService';

const props = defineProps({
  jornada: {
    type: Object,
    default: null
  }
});
const emit = defineEmits(['saved', 'close']);

const nombre = ref('');
const activo = ref(true);
const errorNombre = ref(false);
const errorApi = ref('');
const errorBloques = ref('');
const loading = ref(false);
const mensaje = ref('');
const exito = ref(true);
const bloquesHorarios = ref([]);
const indexBloque = ref(0);
const categoria = ref('0');
const blockBloquesHorarios = ref(false);

onMounted(async () => {
  if(props.jornada && props.jornada.id) {
    nombre.value = props.jornada.nombre;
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
        return bloque;
      });
    }
    categoria.value = props.jornada.categoria || '0';
    const existsHorario = await horarioService.existsHorarioDistributivo();
    if(existsHorario && props.jornada?.id){
      blockBloquesHorarios.value = true
    }
  }
});

function validarNombre() {
  errorNombre.value = !nombre.value.trim();
}

function validarBloques() {
  return bloquesHorarios.value.length === 0 || 
         bloquesHorarios.value.some(bh => !bh.hora_inicio || !bh.hora_fin);
}

const isSaveButtonDisabled = computed(() => {
  return nombre.value.trim() === '' || categoria.value === '0' || validarBloques();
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
    if (props.jornada?.id) {
      const resultUpdate = await jornadaService.updateJornada(props.jornada.id, data);
      if (!resultUpdate.success) throw new Error(resultUpdate.message);
      if (bloquesHorarios.value.length > 0 && !blockBloquesHorarios.value) {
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
.obligatorio::after {
  content: '*';
  color: red;
  margin-left: 2px;
}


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
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>