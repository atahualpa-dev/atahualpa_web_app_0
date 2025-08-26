<template>
  <div class="w-full h-full mx-auto p-0 m-0 justify-center">
    <div v-if="visibleConfirmationView" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <VentanaConfirmacion :message="confirmationMessage" @response="handleConfirmationResponse" />
    </div>
    <div>
      <SideBarView />
    </div>
    
    <!-- Notificación -->
    <div v-show="notificacionActiva" class="fixed top-3 right-3 z-50">
      <Notificacion
        :message="mensajeNotificacion"
        :type="notificationType"
        @close-notification="notificacionActiva = false">
      </Notificacion>
    </div>
    
    <!-- Formulario de usuario -->
    <div v-if="formularioActivo" class="fixed inset-0 z-40 bg-black bg-opacity-50 flex items-center justify-center">
      <FormularioUsuario 
        :formularioActivo="formularioActivo" 
        @closeForm="formularioActivo = false" 
        :mode="mode"
        :usuario="usuarioEditar" 
        @formResult="showNotification">
      </FormularioUsuario>
    </div>
    
    <main id="content" class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto flex flex-col items-center">
      <div class="absolute p-1 left-5 my-3 group" id="notificaciones-solicitudes">
        <router-link to="/gestion-solicitudes-recuperacion">
          <img :src="notificationIcon" class="w-9 h-9" alt="Notificaciones solicitudes de recuperación de cuenta"/>
        </router-link>
        <p class="text-white bg-red-600 rounded-full text-xs absolute right-0 top-0 px-2 py-0.5">{{ solicitudesCount }}</p>
        <span class="absolute top-full left-0 mt-2 bg-black text-white text-xs px-2 py-1 rounded opacity-0 group-hover:opacity-100 transition-opacity duration-300">
          Solicitudes recuperación de cuenta
        </span>
      </div>
      
      <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
        Usuarios y roles
      </h2>
      
      <section class="w-full mt-5 flex flex-wrap justify-center items-start gap-3 lg:gap-5 py-2">
        <input
          v-model="busqueda"
          type="text"
          placeholder="Buscar (eg: nombre usuario, email)"
          class="base-input w-full md:w-2/5 border-2 border-gray-400"
          maxlength="150"
          @input="buscarUsuarios"
        />
        <button
          @click="nuevoUsuario"
          class="base-button py-2 text-sm px-3 hover:scale-100"
        >
          + Nuevo usuario
        </button>
      </section>
      
      <section class="w-full px-3 relative z-[1]">
        <!-- Tabla con scroll solo en móviles -->
        <div class="block md:hidden">
          <div class="relative overflow-x-auto shadow-md sm:rounded-lg">
            <div class="block w-full py-1 align-middle">
              <div class="overflow-y-auto max-h-[80vh]">
                <table class="w-full divide-y divide-gray-200 border border-gray-300">
                  <thead class="bg-gray-100 text-sm">
                    <tr>
                      <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Usuario</th>
                      <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Nombre</th>
                      <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Email</th>
                      <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase tracking-wider border">Roles</th>
                      <th class="sticky top-0 z-20 bg-gray-200 px-3 py-2 text-center text-xs font-medium text-gray-700 uppercase tracking-wider border">Acciones</th>
                    </tr>
                  </thead>
                  <tbody class="bg-white divide-y divide-gray-200">
                    <tr v-if="!loading && usuarios.length === 0">
                      <td colspan="5" class="text-center py-6 text-gray-500">No hay usuarios para mostrar.</td>
                    </tr>
                    <tr v-else v-for="usuario in usuarios" :key="usuario.id" :class="{'bg-gray-100': usuario.id % 2 === 0}">
                      <td class="px-3 py-2 whitespace-nowrap text-sm font-medium text-gray-900 border">
                        {{ usuario.username ? usuario.username : 'Sin username' }}
                      </td>
                      <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">
                        {{ usuario.first_name ? usuario.first_name : 'Sin nombre' }} 
                        {{ usuario.last_name ? usuario.last_name : 'Sin apellido' }}
                      </td>
                      <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">
                        {{ usuario.email ? usuario.email : 'Sin email' }}
                      </td>
                      <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border">
                        <span v-for="rolId in usuario.groups" :key="rolId" 
                          class="inline-block capitalize mb-2 bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded mr-1">
                          {{ getGroupName(rolId) }}
                        </span>
                      </td>
                      <td class="px-3 py-2 whitespace-nowrap text-sm text-gray-900 border text-center">
                        <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                          <button @click="abrirEditar(usuario)"
                            class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                            title="Editar" aria-label="Editar usuario" :disabled="loading">
                            <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                          </button>
                          <button @click="eliminarUsuario(usuario)"
                            class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                            title="Eliminar" aria-label="Eliminar usuario" :disabled="loading">
                            <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                          </button>
                        </div>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Tabla normal en escritorio -->
        <div class="hidden md:block">
          <div class="w-full py-6 px-3 overflow-x-auto">
            <table class="w-full bg-white shadow-xl rounded-lg overflow-hidden">
              <thead class="bg-gray-100 text-sm">
                <tr>
                  <th class="py-2 px-4">Usuario</th>
                  <th class="py-2 px-4">Nombre</th>
                  <th class="py-2 px-4">Email</th>
                  <th class="py-2 px-4">Roles</th>
                  <th class="py-2 px-4">Acciones</th>
                </tr>
              </thead>
              <tbody>
                <tr v-if="!loading && usuarios.length === 0">
                  <td colspan="5" class="text-center py-6 text-gray-500">No hay usuarios para mostrar.</td>
                </tr>
                <tr v-else v-for="usuario in usuarios" :key="usuario.id" class="text-xs text-gray-800 border-b border-gray-300">
                  <td class="py-2 px-4">{{ usuario.username ? usuario.username : 'Sin username' }}</td>
                  <td class="py-2 px-4">
                    {{ usuario.first_name ? usuario.first_name : 'Sin nombre' }} 
                    {{ usuario.last_name ? usuario.last_name : 'Sin apellido' }}
                  </td>
                  <td class="py-2 px-4">{{ usuario.email ? usuario.email : 'Sin email' }}</td>
                  <td class="py-2 px-1">
                    <span v-for="rolId in usuario.groups" :key="rolId" 
                      class="inline-block capitalize mb-2 bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded mr-1">
                      {{ getGroupName(rolId) }}
                    </span>
                  </td>
                  <td class="py-2 px-4">
                    <div class="flex flex-wrap lg:flex-nowrap items-center justify-center gap-2">
                      <button @click="abrirEditar(usuario)"
                        class="bg-yellow-400 hover:bg-yellow-500 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-yellow-400"
                        title="Editar" aria-label="Editar usuario" :disabled="loading">
                        <img :src="editIcon" class="w-7 h-7" alt="Editar" />
                      </button>
                      <button @click="eliminarUsuario(usuario)"
                        class="bg-red-500 hover:bg-red-600 text-white px-2 py-1 rounded text-xs focus:outline focus:ring-2 focus:ring-red-400"
                        title="Eliminar" aria-label="Eliminar usuario" :disabled="loading">
                        <img :src="deleteIcon" class="w-7 h-7" alt="Eliminar" />
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>
      
      <div v-if="loading" class="flex justify-center items-center py-8">
        <span class="loader"></span>
        <span class="ml-2 text-gray-500">Cargando...</span>
      </div>
      
      <div v-if="error" class="text-center text-red-600 py-4">{{ error }}</div>
      
      <div class="flex flex-wrap justify-center items-center gap-2 mt-4">
        <button class="px-3 py-1 rounded" :disabled="currentPage === 1 || loading" @click="prevPage"
          :class="{ 'cursor-not-allowed': currentPage === 1 || loading }" aria-label="Página anterior">
          <img :src="backArrowIcon" alt="previous page" class="w-9 h-9 hover:scale-105" />
        </button>
        <span class="font-medium">Página {{ currentPage }} de {{ totalPages }}</span>
        <button class="px-3 py-1 rounded" :disabled="currentPage >= totalPages || usuarios.length === 0 || loading"
          @click="nextPage"
          :class="{ 'cursor-not-allowed': currentPage >= totalPages || usuarios.length === 0 || loading }" aria-label="Página siguiente">
          <img :src="nextArrowIcon" alt="next page" class="w-9 h-9 hover:scale-110" />
        </button>
      </div>
    </main>
  </div>
</template>

<script setup>
import SideBarView from '../components/SideBarView.vue';
import { useUserStore } from '../stores/userStore.js';
import { ref, computed, onMounted } from 'vue';
import FormularioUsuario from '../components/usuarios/FormularioUsuario.vue';
import Notificacion from '../components/Notificacion.vue';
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
const notificationType = ref('success');
const mode = ref('create');

const usuarios = ref([])
const grupos = ref([])
const loading = ref(true)
const error = ref('')
const usuarioEditar = ref(null)
const busqueda = ref('')
// Modal de confirmación para eliminar usuario
import VentanaConfirmacion from '../components/VentanaConfirmacion.vue';
const visibleConfirmationView = ref(false);
const confirmationMessage = ref('');
const usuarioEliminar = ref(null);

// Paginación
const currentPage = ref(1)
const totalPages = ref(1)
const pageSize = ref(20)

const solicitudesCount = ref(0);

const setSolitudesCount = async () => {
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
    totalPages.value = Math.max(1, Math.ceil(count / pageSize.value))
    
    if (usuarios.value.length === 0 && page > 1) {
      cargarUsuarios(page - 1)
      return
    }
    currentPage.value = page
  } catch (e) {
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
  usuarioEliminar.value = usuario;
  confirmationMessage.value = `¿Seguro que deseas eliminar a ${usuario.username}?`;
  visibleConfirmationView.value = true;
}

async function handleConfirmationResponse(response) {
  visibleConfirmationView.value = false;
  if (!response) return;
  try {
    await axios.delete(`usuarios/${usuarioEliminar.value.id}/`)
    showNotification(true, 'Usuario eliminado correctamente')
    cargarUsuarios(currentPage.value)
  } catch (e) {
    showNotification(false, e.response?.data?.detail || 'No se pudo eliminar el usuario')
  }
}

let debouncerTimer = null;
function buscarUsuarios() {
  if (debouncerTimer) clearTimeout(debouncerTimer)
  debouncerTimer = setTimeout(() => {
    cargarUsuarios(1)
  }, 900)
}

function showNotification(result, message = '') {
  notificacionActiva.value = true;
  notificationType.value = result ? 'success' : 'error';
  mensajeNotificacion.value = message || (result ? 'Operación exitosa' : 'Error en la operación');
  setTimeout(() => {
    notificacionActiva.value = false;
  }, 5000);
  if (result) {
    cargarUsuarios(currentPage.value)
  }
}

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
table {
  font-size: 0.75rem;
  min-width: max-content;
}

@media (max-width: 768px) {
  .overflow-x-auto {
    -webkit-overflow-scrolling: touch; 
    overflow-x: auto;
    display: block;
    width: 100vw;
    margin-left: -1rem;
    margin-right: -1rem;
  }
  
  table {
    white-space: nowrap;
  }
  
  th, td {
    min-width: 80px;
  }
}

.border {
  border: 1px solid #e2e8f0;
}

tr:not(:first-child):hover {
  background-color: #f8fafc;
}

@media (max-width: 768px) {
  thead {
    position: sticky;
    top: 0;
    z-index: 10;
  }
}

.loader {
  border: 2px solid #f3f3f3;
  border-top: 2px solid #3498db;
  border-radius: 50%;
  width: 24px;
  height: 24px;
  animation: spin 1s linear infinite;
  display: inline-block;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>