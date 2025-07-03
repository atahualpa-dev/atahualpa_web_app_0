<template>
  <div class="modal">
    <form @submit.prevent="guardar">
      <label>Cédula</label>
      <input v-model="form.cedula" required class="input" />
      <label>Categoría</label>
      <input v-model="form.categoria" class="input" />
      <label>Primer Nombre</label>
      <input v-model="form.primer_nombre" required class="input" />
      <label>Segundo Nombre</label>
      <input v-model="form.segundo_nombre" class="input" />
      <label>Apellido Paterno</label>
      <input v-model="form.apellido_paterno" required class="input" />
      <label>Apellido Materno</label>
      <input v-model="form.apellido_materno" class="input" />
      <label>Nivel Educación</label>
      <input v-model="form.nivel_educacion" class="input" />
      <label>Título</label>
      <input v-model="form.titulo" class="input" />
      <label>Fecha Nacimiento</label>
      <input v-model="form.fecha_nacimiento" type="date" class="input" />
      <label>Fecha Ingreso Magisterio</label>
      <input v-model="form.fecha_ingreso_magisterio" type="date" class="input" />
      <label>Fecha Ingreso IE</label>
      <input v-model="form.fecha_ingreso_ie" type="date" class="input" />
      <label>Dirección</label>
      <input v-model="form.direccion" class="input" />
      <label>Correo Electrónico</label>
      <input v-model="form.correo_electronico" type="email" class="input" />
      <label>Teléfono</label>
      <input v-model="form.telefono" class="input" />
      <label>Horario</label>
      <input v-model="form.horario" class="input" />
      <label>Activo</label>
      <input type="checkbox" v-model="form.activo" />

      <!-- Select de Usuario -->
      <label>Usuario</label>
      <select v-model="form.usuario" required class="input">
        <option disabled value="">Seleccione un usuario</option>
        <option v-for="usuario in usuarios" :key="usuario && usuario.id" :value="usuario && usuario.id">
          {{ usuario && usuario.username }}
        </option>
      </select>

      <!-- Select de Relación Laboral -->
      <label>Relación Laboral</label>
      <select v-model="form.relacion_laboral" required class="input">
        <option disabled value="">Seleccione una relación laboral</option>
        <option v-for="relacion in relaciones" :key="relacion && relacion.id" :value="relacion && relacion.id">
          {{ relacion && relacion.nombre }}
        </option>
      </select>

      <div class="mt-2">
        <button type="submit" class="btn btn-primary">Guardar</button>
        <button type="button" @click="$emit('close')" class="btn">Cancelar</button>
      </div>
    </form>
  </div>
</template>

<script setup>
import { reactive, watch, ref, onMounted } from 'vue';
import docenteService from '@/services/docentes';
import userService from '@/services/userService';
import relacionesService from '@/services/relaciones';

const props = defineProps({ docente: Object });
const emit = defineEmits(['close', 'saved']);

const form = reactive({
  cedula: '',
  categoria: '',
  primer_nombre: '',
  segundo_nombre: '',
  apellido_paterno: '',
  apellido_materno: '',
  nivel_educacion: '',
  titulo: '',
  fecha_nacimiento: '',
  fecha_ingreso_magisterio: '',
  fecha_ingreso_ie: '',
  direccion: '',
  correo_electronico: '',
  telefono: '',
  horario: '',
  activo: true,
  usuario_id: null,
  relacion_laboral_id: null,
  usuario: null,
  relacion_laboral: null,
});

const usuarios = ref([]);
const relaciones = ref([]);

onMounted(async () => {
  try {
    const usuariosRes = await userService.list();
    usuarios.value = Array.isArray(usuariosRes.data.results) ? usuariosRes.data.results : [];

    const relacionesRes = await relacionesService.list();
    relaciones.value = Array.isArray(relacionesRes.data.results) ? relacionesRes.data.results : [];
  } catch (e) {
    usuarios.value = [];
    relaciones.value = [];
  }
});

watch(() => props.docente, (nuevo) => {
  if (nuevo) {
    Object.assign(form, nuevo);
  } else {
    Object.keys(form).forEach(k => {
      form[k] = (typeof form[k] === 'boolean') ? true : '';
    });
    form.usuario_id = null;
    form.relacion_laboral_id = null;
  }
}, { immediate: true });

const guardar = async () => {
  if (props.docente && props.docente.id) {
    await docenteService.update(props.docente.id, form);
  } else {
    await docenteService.create(form);
  }
  emit('saved');
  emit('close');
};
</script>