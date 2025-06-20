<template>
    <div class="w-full h-full mx-auto m-0 p-0 justify-center">
        <!-- Notificación -->
        <div v-show="notificacionActiva" id="notificacion" 
            class=" bg-white z-40 px-4 py-3 absolute right-3 top-3 border-l-4 border-l-amber-500
                text-sm text-gray-800 shadow-lg rounded-md transition-all duration-200 ease-in-out">
            <p>{{ mensajeNotificacion }}</p>
            <button class="mt-1 bg-amber-100 px-2 py-1 rounded text-amber-600 hover:text-amber-700 focus:outline-none"
                @click="notificacionActiva = false">
                Ok
            </button>
        </div>
        <div class="fixed inset-0 bg-black opacity-50 z-20" @click="closeForm" v-if="formularioActivo"></div> <!--Overlay-->

        <div id="formulario-usuario"
            class="fixed inset-0 z-30 bg-black bg-opacity-50 flex items-center justify-center p-4"
            v-if="formularioActivo">
            <FormularioUsuario 
                :formularioActivo="formularioActivo" 
                @closeForm="formularioActivo = false" 
                :mode="mode"
                :usuario="usuarioEditar"
                @formResult="showNotification"></FormularioUsuario>
        </div>

        <div>
            <SideBarView />
        </div>

        <div id="content" class="md:fixed inset-0 md:ml-[35%] lg:ml-[20%] p-4">
            <section class="base-flex-col items-center md:mt-2 xl:mt-4 px-5 text-sm">
                <h2 class="base-h2 text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 lg:w-3/5 rounded-md border-4 border-b-azul-oscuro">Usuarios y accesos al sistema</h2>
                <div class="w-full mt-5 flex flex-wrap justify-center gap-3 lg:gap-5">
                    <input class="md:w-2/5 base-input border-2 border-gray-400" maxlength="150" type="text"
                        placeholder="Buscar usuarios..." v-model="busqueda" />
                    <button class="base-button hover:scale-100" @click="nuevoUsuario">Nuevo usuario</button>
                </div>

                <!-- Listado de usuarios -->
                <div v-if="loading" class="text-center py-8">Cargando usuarios...</div>
                <div v-else>
                  <table class="min-w-full bg-white shadow rounded-lg overflow-hidden">
                    <thead class="bg-gray-100">
                      <tr>
                        <th class="py-2 px-4">Usuario</th>
                        <th class="py-2 px-4">Nombre</th>
                        <th class="py-2 px-4">Email</th>
                        <th class="py-2 px-4">Roles</th>
                        <th class="py-2 px-4">Acciones</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr v-for="usuario in usuariosFiltrados" :key="usuario.id">
                        <td class="py-2 px-4">{{ usuario.username }}</td>
                        <td class="py-2 px-4">{{ usuario.first_name }} {{ usuario.last_name }}</td>
                        <td class="py-2 px-4">{{ usuario.email }}</td>
                        <td class="py-2 px-4">
                          <span v-for="rolId in usuario.groups" :key="rolId" class="inline-block bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded mr-1">
                            {{ getGroupName(rolId) }}
                          </span>
                        </td>
                        <td class="py-2 px-4 flex gap-2">
                          <button @click="abrirEditar(usuario)" class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs">Editar</button>
                          <button @click="eliminarUsuario(usuario)" class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs">Eliminar</button>
                        </td>
                      </tr>
                    </tbody>
                  </table>
                </div>

                <!-- Feedback -->
                <div v-if="mensaje" class="fixed bottom-4 right-4 bg-green-100 text-green-800 px-4 py-2 rounded shadow">
                  {{ mensaje }}
                </div>
                <div v-if="error" class="fixed bottom-4 right-4 bg-red-100 text-red-800 px-4 py-2 rounded shadow">
                  {{ error }}
                </div>
            </section>
        </div>
    </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import { useUserStore } from '../stores/userStore.js';
import { ref, computed, onMounted } from 'vue';
import FormularioUsuario from '../components/usuarios/FormularioUsuario.vue';
import axios from '../axios'
const userStore = useUserStore();
const formularioActivo = ref(false);
const notificacionActiva = ref(false);
const mensajeNotificacion = ref('');
const mode = ref('create');

const usuarios = ref([])
const grupos = ref([])
const loading = ref(true)
const mensaje = ref('')
const error = ref('')
const usuarioEditar = ref(null)
const busqueda = ref('')

function getGroupName(groupId) {
  const group = grupos.value.find(g => g.id === groupId)
  return group ? group.name : groupId
}

async function cargarUsuarios() {
  loading.value = true
  try {
    const res = await axios.get('usuarios/')
    usuarios.value = Array.isArray(res.data.results) ? res.data.results.filter(u => u) : []
  } catch (e) {
    error.value = 'Error al cargar usuarios'
  }
  loading.value = false
}

async function cargarGrupos() {
  try {
    const res = await axios.get('usuarios/groups/')
    grupos.value = res.data
  } catch (e) {
    error.value = 'Error al cargar roles'
  }
}

function abrirEditar(usuario) {
  usuarioEditar.value = { ...usuario }
  formularioActivo.value = true
  mode.value = 'update'
}

function nuevoUsuario() {
  usuarioEditar.value = null
  formularioActivo.value = true
  mode.value = 'create'
}

async function eliminarUsuario(usuario) {
  if (confirm(`¿Seguro que deseas eliminar a ${usuario.username}?`)) {
    try {
      await axios.delete(`usuarios/${usuario.id}/`)
      mensaje.value = 'Usuario eliminado correctamente'
      cargarUsuarios()
    } catch (e) {
      error.value = e.response?.data?.detail || 'No se pudo eliminar el usuario'
    }
  }
}

const usuariosFiltrados = computed(() => {
  if (!busqueda.value) return usuarios.value
  return usuarios.value.filter(u =>
    u.username.toLowerCase().includes(busqueda.value.toLowerCase()) ||
    u.first_name.toLowerCase().includes(busqueda.value.toLowerCase()) ||
    u.last_name.toLowerCase().includes(busqueda.value.toLowerCase()) ||
    u.email.toLowerCase().includes(busqueda.value.toLowerCase())
  )
})

function showNotification(result){
    notificacionActiva.value = true;
    mensajeNotificacion.value = result.message;
    setTimeout(() => {
        notificacionActiva.value = false;
    }, 5000);
    cargarUsuarios()
}

onMounted(() => {
  cargarUsuarios()
  cargarGrupos()
})
</script>

<style scoped>
@media (max-width: 640px) {
  table, thead, tbody, th, td, tr { display: block; }
  th, td { padding: 8px 4px; }
  tr { margin-bottom: 1rem; }
}
</style>
