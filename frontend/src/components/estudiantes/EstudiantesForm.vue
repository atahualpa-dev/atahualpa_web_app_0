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
      <label>Correo Electrónico</label>
      <input v-model="form.correo_electronico" type="email" class="input" />
      <label>Teléfono</label>
      <input v-model="form.telefono" class="input" />
      <label>Fecha Nacimiento</label>
      <input v-model="form.fecha_nacimiento" type="date" class="input" />
      <label>Activo</label>
      <input type="checkbox" v-model="form.activo" />
      <!-- representante_id puede ser un select si tienes los datos de representantes -->
      <div class="mt-2">
        <button type="submit" class="btn btn-primary">Guardar</button>
        <button type="button" @click="$emit('close')" class="btn">Cancelar</button>
      </div>
    </form>
  </div>
</template>

<script setup>
import { reactive, watch } from 'vue';
import estudianteService from '@/services/estudiantes';

const props = defineProps({ estudiante: Object });
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  cedula: '',
  primer_nombre: '',
  segundo_nombre: '',
  apellido_patemo: '',
  apellido_matemo: '',
  correo_electronico: '',
  telefono: '',
  fecha_nacimiento: '',
  activo: true,
  representante_id: null,
});

watch(() => props.estudiante, (nuevo) => {
  if (nuevo) Object.assign(form, nuevo);
  else Object.keys(form).forEach(k => form[k] = (typeof form[k] === 'boolean' ? true : ''));
}, { immediate: true });

const guardar = async () => {
  if (props.estudiante && props.estudiante.id) {
    await estudianteService.update(props.estudiante.id, form);
  } else {
    await estudianteService.create(form);
  }
  emit('saved');
  emit('close');
};
</script>