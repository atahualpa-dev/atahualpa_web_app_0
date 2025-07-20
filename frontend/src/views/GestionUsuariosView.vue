<template>
  <div class="w-full h-full mx-auto m-0 p-0 justify-center">
    <!-- Notificación -->
    <div v-show="notificacionActiva" id="notificacion" class=" bg-white z-40 px-4 py-3 absolute right-3 top-3 border-l-4 border-l-amber-500
                text-sm text-gray-800 shadow-lg rounded-md transition-all duration-200 ease-in-out">
      <p>{{ mensajeNotificacion }}</p>
      <button class="mt-1 bg-amber-100 px-2 py-1 rounded text-amber-600 hover:text-amber-700 focus:outline-none"
        @click="notificacionActiva = false">
        Ok
      </button>
    </div>
    <div class="fixed inset-0 bg-black opacity-50 z-20" @click="closeForm" v-if="formularioActivo"></div> <!--Overlay-->

    <div id="formulario-usuario" class="fixed inset-0 z-30 bg-black bg-opacity-50 flex items-center justify-center p-4"
      v-if="formularioActivo">
      <FormularioUsuario :formularioActivo="formularioActivo" @closeForm="formularioActivo = false" :mode="mode"
        :usuario="usuarioEditar" @formResult="showNotification"></FormularioUsuario>
    </div>
    <div>
      <SideBarView />
    </div>
    <div id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto">
      <section class="base-flex-col items-center md:mt-2 xl:mt-3 px-5 text-sm">
        <div class="fixed p-1 left-5 md:left-1/4 md:ml-2 group"  id="notificaciones-solicitudes">
          <router-link to="/gestion-solicitudes-recuperacion">
          <img :src="notificationIcon" class="w-9 h-9" alt="Notificaciones solicitudes de recuperación de cuenta"/>
          </router-link>
          <p class="text-white bg-red-600 rounded-full text-xs absolute right-0 top-0 px-2 py-0.5">{{ solicitudesCount }}</p>
          <span class="absolute top-full left-0 mt-2 bg-black text-white text-xs px-2 py-1 rounded opacity-0 group-hover:opacity-100 transition-opacity duration-300">
            Solicitudes recuperación de cuenta
          </span>
        </div>
        <h2
          class="base-h2 text-lg md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
          Usuarios y roles</h2>
        <div class="w-full mt-5 flex flex-wrap justify-center gap-3 lg:gap-5">
          <input class="md:w-2/5 base-input  border-2 border-gray-400" maxlength="150" type="text"
            placeholder="Buscar (eg: nombre usuario, email)" v-model="busqueda" @input="buscarUsuarios" />
          <button class="base-button text-sm px-3 hover:scale-100" @click="nuevoUsuario">+ Nuevo usuario</button>
        </div>

        <!-- Listado de usuarios -->
        <div v-if="loading" class="text-center py-8">Cargando usuarios...</div>
        <div class="mt-2 md:mt-3 w-full" v-else>
          <div class="overflow-x-auto md:overflow-visible">
            <table class="min-w-full bg-white shadow-xl rounded-lg overflow-hidden">
              <thead class="bg-gray-100 text-sm hidden lg:table-header-group">
                <tr>
                  <th class="py-2 px-4">Usuario</th>
                  <th class="py-2 px-4">Nombre</th>
                  <th class="py-2 px-4">Email</th>
                  <th class="py-2 px-4">Roles</th>
                  <th class="py-2 px-4">Acciones</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="usuario in usuarios" :key="usuario.id"
                  class="text-xs text-gray-800 border-b border-gray-300 block md:table-row mb-3 md:mb-0 align-top">
                  <td class="py-2 px-4 block md:table-cell" data-label="Usuario">
                    {{ usuario.username? usuario.username : 'Sin username' }}
                  </td>
                  <td class="py-2 px-4 block md:table-cell" data-label="Nombre">
                    {{ usuario.first_name? usuario.first_name : 'Sin nombre,' }} 
                    {{ usuario.last_name ? usuario.last_name : 'Sin apellido' }}
                  </td>
                  <td class="py-2 px-4 block md:table-cell" data-label="Email">
                    {{ usuario.email ? usuario.email : 'Sin email' }}
                  </td>
                  <td class="py-2 px-4 block md:table-cell" data-label="Roles">
                    <span v-for="rolId in usuario.groups" :key="rolId" 
                      class="inline-block capitalize mb-2 bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded mr-1">
                      {{ getGroupName(rolId) }}
                    </span>
                    
                  </td>
                  <td class="py-2 px-4 block md:table-cell" data-label="Acciones">
                    <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                      <button @click="abrirEditar(usuario)"
                        class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs">
                        <img :src="editIcon" class="w-7 h-7" alt="Editar">
                      </button>
                      <button @click="eliminarUsuario(usuario)"
                        class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs">
                        <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar">
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>


        <div v-if="!loading && usuarios.length === 0" class="text-center py-8 text-gray-500">
          No hay usuarios para mostrar.
        </div>

        <!-- Controles de paginación -->
        <div class="flex justify-center items-center gap-2 mt-4 " v-if="totalPages > 1">
          <button class="px-3 py-1 rounded" :disabled="currentPage === 1" @click="prevPage"><img :src="backArrowIcon"
              alt="previous page" class="w-9 h-9 hover:scale-105"></button>
          <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
          <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || usuarios.length === 0"
            @click="nextPage"><img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110"></button>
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
import editIcon from '../assets/icons/edit-icon.ico'
import deleteIcon from '../assets/icons/delete-icon.ico'
import backArrowIcon from '../assets/icons/back-arrow-icon.ico'
import nextArrowIcon from '../assets/icons/next-arrow-icon.ico'
import notificationIcon from '../assets/icons/notification-icon.ico'
import solicitudRecuperacionCuentaService from '../services/solicitudRecuperacionCuentaService.js';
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

// Paginación
const currentPage = ref(1)
const totalPages = ref(1)
const pageSize = ref(10)

const solicitudesCount = ref(0);

const setSolitudesCount = async () =>{
  solicitudesCount.value = await solicitudRecuperacionCuentaService.getSolicitudesCount()
}

function getGroupName(groupId) {
  const group = grupos.value.find(g => g.id === groupId)
  return group ? group.name : groupId
}

async function cargarUsuarios(page = 1) {
  loading.value = true
  error.value = ''
  try {
    let url = `usuarios/?page=${page}`
    if (busqueda.value) {
      url += `&search=${encodeURIComponent(busqueda.value)}`
    }
    const res = await axios.get(url)
    usuarios.value = Array.isArray(res.data.results) ? res.data.results.filter(u => u) : []
    const count = res.data.count || 0
    totalPages.value = Math.max(1, Math.ceil(count / pageSize.value - 1))
    // Si la página actual está vacía y no es la primera, retrocede una página
    if (usuarios.value.length === 0 && page > 1) {
      // Solo retrocede si hay menos usuarios que antes
      cargarUsuarios(page - 1)
      return
    }
    currentPage.value = page
  } catch (e) {
    // Si la API devuelve 404, retrocede una página si es posible
    if (page > 1) {
      cargarUsuarios(page - 1)
      return
    }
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
      cargarUsuarios(currentPage.value)
      setTimeout(() => {
        mensaje.value = ''
      }, 5000)
    } catch (e) {
      error.value = e.response?.data?.detail || 'No se pudo eliminar el usuario'
    }
  }
}

let debouncerTimer = null;
function buscarUsuarios() {
  if (debouncerTimer) clearTimeout(debouncerTimer)
  debouncerTimer = setTimeout(() =>{
    cargarUsuarios(1)
  }, 900)
}

function showNotification(result) {
  notificacionActiva.value = true;
  mensajeNotificacion.value = result.message;
  setTimeout(() => {
    notificacionActiva.value = false;
  }, 5000);
  cargarUsuarios(currentPage.value)
}

// Navegación segura
function nextPage() {
  if (currentPage.value < totalPages.value) {
    cargarUsuarios(currentPage.value + 1)
  }
}
function prevPage() {
  if (currentPage.value > 1) {
    cargarUsuarios(currentPage.value - 1)
  }
}

onMounted(async () => {
  cargarUsuarios(1)
  cargarGrupos()
  await setSolitudesCount();
})
</script>

<style scoped>
@media (max-width: 1024px) {

  table,
  tbody,
  td,
  tr {
    display: inline-block;
    margin: 5px;
  }

  td {
    padding: 8px 4px;
    margin-bottom: 5px;
  }


  th {
    display: none;
    margin: 0;
  }

  td[data-label]:before {
    content: attr(data-label);
    font-weight: 600;
    display: block;
    margin-bottom: 0.25rem;
  }
}
</style>
