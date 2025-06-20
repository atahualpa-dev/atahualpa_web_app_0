<template>
  <div class="container mx-auto p-4">
    <h1 class="text-2xl font-bold mb-4">Gestión de Usuarios</h1>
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
          <tr v-for="usuario in usuarios" :key="usuario.id">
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

    <!-- Modal para editar usuario -->
    <FormularioUsuario
      v-if="usuarioEditar"
      :formularioActivo="true"
      :mode="'update'"
      :usuarioEditar="usuarioEditar"
      @closeForm="usuarioEditar=null"
      @formResult="handleFormResult"
    />

    <!-- Modal para asignar roles -->
    <RolesModal v-if="usuarioRoles" :usuario="usuarioRoles" :grupos="grupos" @close="usuarioRoles=null" @saved="recargarUsuarios" />

    <!-- Feedback -->
    <div v-if="mensaje" class="fixed bottom-4 right-4 bg-green-100 text-green-800 px-4 py-2 rounded shadow">
      {{ mensaje }}
    </div>
    <div v-if="error" class="fixed bottom-4 right-4 bg-red-100 text-red-800 px-4 py-2 rounded shadow">
      {{ error }}
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from '../axios'
import FormularioUsuario from '../components/usuarios/FormularioUsuario.vue'

const usuarios = ref([])
const grupos = ref([])
const loading = ref(true)
const mensaje = ref('')
const error = ref('')
const usuarioEditar = ref(null)
const usuarioRoles = ref(null)

function getGroupName(groupId) {
  const group = grupos.value.find(g => g.id === groupId)
  return group ? group.name : groupId
}

async function cargarUsuarios() {
  loading.value = true
  try {
    const res = await axios.get('usuarios/')
    // Filtra usuarios nulos o indefinidos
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
}

function abrirRoles(usuario) {
  usuarioRoles.value = { ...usuario }
}

async function eliminarUsuario(usuario) {
  if (confirm(`¿Seguro que deseas eliminar a ${usuario.username}?`)) {
    try {
      await axios.delete(`usuarios/${usuario.id}/`)
      mensaje.value = 'Usuario eliminado correctamente'
      recargarUsuarios()
    } catch (e) {
      error.value = e.response?.data?.detail || 'No se pudo eliminar el usuario'
    }
  }
}

function recargarUsuarios() {
  cargarUsuarios()
  usuarioEditar.value = null
  usuarioRoles.value = null
}

function handleFormResult(result) {
  if (result.success) {
    mensaje.value = result.message
    recargarUsuarios()
  } else {
    error.value = result.message
  }
  usuarioEditar.value = null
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