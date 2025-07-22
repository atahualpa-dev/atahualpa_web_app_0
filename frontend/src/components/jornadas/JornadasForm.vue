<template>
  <form @submit.prevent="handleSubmit" class="space-y-4">
    <div>
      <label class="block font-semibold">Nombre:</label>
      <input v-model="nombre" required maxlength="60" class="w-full border rounded px-2 py-1" />
    </div>
    <div>
      <label class="block font-semibold">Hora de inicio:</label>
      <input v-model="hora_inicio" type="time" required class="w-full border rounded px-2 py-1" />
    </div>
    <div>
      <label class="block font-semibold">Hora de finalización:</label>
      <input v-model="hora_finalizacion" type="time" required class="w-full border rounded px-2 py-1" />
    </div>
    <div>
      <label class="inline-flex items-center">
        <input type="checkbox" v-model="activo" class="mr-2" /> Activo
      </label>
    </div>
    <div class="flex gap-2">
      <button type="submit" class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">Guardar</button>
      <button type="button" @click="$emit('close')" class="bg-gray-300 px-4 py-2 rounded">Cancelar</button>
    </div>
  </form>
</template>

<script setup>
import { ref, watch, onMounted } from 'vue';
import jornadaService from '@/services/jornadaService';

const props = defineProps({
  jornada: {
    type: Object,
    default: null
  }
});
const emit = defineEmits(['saved', 'close']);

const nombre = ref('');
const hora_inicio = ref('');
const hora_finalizacion = ref('');
const activo = ref(true);

watch(() => props.jornada, (j) => {
  if (j) {
    nombre.value = j.nombre || '';
    hora_inicio.value = j.hora_inicio || '';
    hora_finalizacion.value = j.hora_finalizacion || '';
    activo.value = j.activo !== undefined ? j.activo : true;
  } else {
    nombre.value = '';
    hora_inicio.value = '';
    hora_finalizacion.value = '';
    activo.value = true;
  }
}, { immediate: true });

const handleSubmit = async () => {
  const data = {
    nombre: nombre.value,
    hora_inicio: hora_inicio.value,
    hora_finalizacion: hora_finalizacion.value,
    activo: activo.value
  };
  if (props.jornada && props.jornada.id) {
    await jornadaService.updateJornada(props.jornada.id, data);
  } else {
    await jornadaService.createJornada(data);
  }
  emit('saved');
  emit('close');
};
</script>
