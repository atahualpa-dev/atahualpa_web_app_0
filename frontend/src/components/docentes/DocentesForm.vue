<template>
  <div class="fixed inset-0 flex items-center justify-center bg-black bg-opacity-30 z-50">
    <div class="bg-white rounded-lg shadow-lg w-full max-w-lg p-8 relative"
         style="max-height: 90vh; display: flex; flex-direction: column;">
      <button
        class="absolute top-4 right-4 text-gray-400 hover:text-gray-600 text-xl"
        @click="$emit('close')"
        title="Cerrar"
      >×</button>
      <h2 class="text-xl font-bold mb-6">Nuevo Docente</h2>
      <!-- Mensaje de confirmación -->
      <div v-if="mensaje.text" :class="mensaje.exito ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'" class="mb-4 px-4 py-2 rounded text-center font-semibold">
        {{ mensaje.text }}
      </div>
      <!-- Contenedor desplazable -->
      <div style="overflow-y: auto; flex: 1;">
        <form @submit.prevent="guardar" class="space-y-4">
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-semibold mb-1">Cédula*</label>
              <input v-model="form.cedula" required class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Categoría</label>
              <select v-model="form.categoria" class="input-form">
                <option disabled value="">Seleccione una categoría</option>
                <option value="A">A</option>
                <option value="B">B</option>
                <option value="C">C</option>
                <option value="D">D</option>
                <option value="E">E</option>
                <option value="F">F</option>
                <option value="G">G</option>
                <option value="H">H</option>
                <option value="I">I</option>
                <option value="CONTRATO">CONTRATO</option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Primer Nombre*</label>
              <input v-model="form.primer_nombre" required class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Segundo Nombre</label>
              <input v-model="form.segundo_nombre" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Apellido Paterno*</label>
              <input v-model="form.apellido_paterno" required class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Apellido Materno</label>
              <input v-model="form.apellido_materno" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Nivel Educación*</label>
              <input v-model="form.nivel_educacion" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Título*</label>
              <input v-model="form.titulo" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Fecha Nacimiento*</label>
              <input v-model="form.fecha_nacimiento" type="date" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Fecha Ingreso Magisterio*</label>
              <input v-model="form.fecha_ingreso_magisterio" type="date" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Fecha Ingreso IE*</label>
              <input v-model="form.fecha_ingreso_ie" type="date" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Dirección*</label>
              <input v-model="form.direccion" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Correo Electrónico*</label>
              <input v-model="form.correo_electronico" type="email" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Teléfono</label>
              <input v-model="form.telefono" class="input-form" />
            </div>
            <div>
              <label class="block text-sm font-semibold mb-1">Horario</label>
              <select v-model="form.horario" class="input-form">
                <option disabled value="">Seleccione un horario</option>
                <option value="MATUTINA">MATUTINA</option>
                <option value="VESPERTINA">VESPERTINA</option>
                <option value="AMBOS">AMBOS</option>
              </select>
            </div>
          </div>
          <div class="flex items-center gap-2 mt-2">
            <input
              type="checkbox"
              :checked="form.activo"
              id="activo"
              class="accent-blue-600"
              @change="confirmarActivo($event)"
            />
            <label for="activo" class="text-sm">Activo</label>
          </div>
          <div>
            <label class="block text-sm font-semibold mb-1">Usuario*</label>
            <select v-model="form.usuario" required class="input-form">
              <option disabled value="">Seleccione un usuario</option>
              <option v-for="usuario in usuarios" :key="usuario && usuario.id" :value="usuario && usuario.id">
                {{ usuario && usuario.username }}
              </option>
            </select>
          </div>
          <div>
            <label class="block text-sm font-semibold mb-1">Relación Laboral*</label>
            <select v-model="form.relacion_laboral" required class="input-form">
              <option disabled value="">Seleccione una relación laboral</option>
              <option v-for="relacion in relaciones" :key="relacion && relacion.id" :value="relacion && relacion.id">
                {{ relacion && relacion.nombre }}
              </option>
            </select>
          </div>
          <div class="flex justify-end gap-2 mt-6">
            <button type="button" @click="$emit('close')" class="px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition">Cancelar</button>
            <button type="submit" class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 transition">Guardar</button>
          </div>
        </form>
      </div>
    </div>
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
const mensaje = reactive({ text: '', exito: true });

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
    // Asegura que los selects reciban el id
    form.usuario = nuevo.usuario?.id || nuevo.usuario || '';
    form.relacion_laboral = nuevo.relacion_laboral?.id || nuevo.relacion_laboral || '';
  } else {
    Object.keys(form).forEach(k => {
      form[k] = (typeof form[k] === 'boolean') ? true : '';
    });
    form.usuario_id = null;
    form.relacion_laboral_id = null;
  }
}, { immediate: true });

const guardar = async () => {
  try {
    if (props.docente && props.docente.id) {
      await docenteService.update(props.docente.id, form);
      mensaje.text = 'Docente actualizado correctamente.';
    } else {
      await docenteService.create(form);
      mensaje.text = 'Docente creado correctamente.';
    }
    mensaje.exito = true;
    emit('saved');
    setTimeout(() => {
      mensaje.text = '';
      emit('close');
    }, 1200);
  } catch (e) {
    mensaje.text = 'Ocurrió un error al guardar el docente.';
    mensaje.exito = false;
    setTimeout(() => mensaje.text = '', 2500);
  }
};

function confirmarActivo(event) {
  // Si se va a desmarcar (inhabilitar)
  if (form.activo && !event.target.checked) {
    if (confirm('¿Está seguro de inhabilitar este registro?')) {
      form.activo = false;
    } else {
      // Si cancela, deja el checkbox marcado
      event.target.checked = true;
    }
  } else {
    form.activo = event.target.checked;
  }
}
</script>

<style scoped>
.input-form {
  @apply w-full px-3 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-200 transition;
}
</style>