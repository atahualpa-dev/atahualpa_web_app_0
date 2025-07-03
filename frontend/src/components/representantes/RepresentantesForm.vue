<template>
  <div class="modal">
    <form @submit.prevent="guardar">
      <label>Cédula</label>
      <input v-model="form.cedula" required class="input" />
      <label>Primer Nombre</label>
      <input v-model="form.primer_nombre" required class="input" />
      <label>Segundo Nombre</label>
      <input v-model="form.segundo_nombre" class="input" />
      <label>Apellido Paterno</label>
      <input v-model="form.apellido_patemo" required class="input" />
      <label>Apellido Materno</label>
      <input v-model="form.apellido_matemo" class="input" />
      <label>Dirección</label>
      <input v-model="form.direccion" class="input" />
      <label>Correo Electrónico</label>
      <input v-model="form.correo_electronico" type="email" class="input" />
      <label>Teléfono</label>
      <input v-model="form.telefono" class="input" />
      <label>Activo</label>
      <input type="checkbox" v-model="form.activo" />
      <div class="mt-2">
        <button type="submit" class="btn btn-primary">Guardar</button>
        <button type="button" @click="$emit('close')" class="btn">Cancelar</button>
      </div>
    </form>
  </div>
</template>

<script setup>
import { reactive, watch } from 'vue';
import representantesService from '@/services/representantes';

const props = defineProps({ representante: Object });
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  cedula: '',
  primer_nombre: '',
  segundo_nombre: '',
  apellido_patemo: '',
  apellido_matemo: '',
  direccion: '',
  correo_electronico: '',
  telefono: '',
  activo: true,
});

watch(() => props.representante, (nuevo) => {
  if (nuevo) Object.assign(form, nuevo);
  else {
    form.cedula = '';
    form.primer_nombre = '';
    form.segundo_nombre = '';
    form.apellido_patemo = '';
    form.apellido_matemo = '';
    form.direccion = '';
    form.correo_electronico = '';
    form.telefono = '';
    form.activo = true;
  }
}, { immediate: true });

const guardar = async () => {
  if (props.representante && props.representante.id) {
    await representantesService.update(props.representante.id, form);
  } else {
    await representantesService.create(form);
  }
  emit('saved');
  emit('close');
};
</script>