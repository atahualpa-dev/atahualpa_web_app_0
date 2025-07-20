<template>
    <div class="flex flex-col items-center bg-blanco border-2 border-gray-300 rounded-md shadow-2xl shadow-black/40
        px-5 py-3 md:px-10 md:py-8  md:w-2/5 mt-16 md:mt-0">
        <h1 class="base-h1 text-2xl md:text-3xl">Bienvenido</h1>
        <p class="info-text base-p text-lg md:text-base mt-1 lg:mt-2 text-center">Inicie sesión para comenzar</p>
        <form class="mt-3 md:mt-5 base-flex-col" @submit.prevent="handleLogin">
            <input v-model="username" 
            class="bg-white py-2 px-3 rounded-lg border-2 text-gray-600
            border-gray-300 text-lg md:text-base outline-none focus:border-2 focus:border-sky-700
            placeholder:text-gray-400 transition-all duration-150 ease-in-out"
            type="text" maxlength="255" required
                placeholder="Usuario.....">
            <div class="relative w-full">
                <input v-model="password" :type="verContrasena ? 'text' : 'password'" required
                    class="bg-white py-2 px-3 pr-10 rounded-lg border-2 text-gray-600
                        border-gray-300 text-lg w-full md:text-base outline-none focus:border-2 focus:border-sky-700
                        placeholder:text-gray-400 transition-all duration-150 ease-in-out"
                    placeholder="Contraseña..." maxlength="255" />
                <button type="button" @click.stop.prevent="verContrasena = !verContrasena" class="absolute right-2 top-1/2 transform -translate-y-1/2 w-8 h-8 flex 
                    items-center justify-center hover:bg-gray-200 rounded-full">
                    <img :src="verContrasena ? visibleIco : hiddenIco" alt="icono ver contraseña"
                        class="h-6 md:h-7 object-contain" />
                </button>
            </div>
            <button
                class="base-p text-xl md:text-base base-button mt-3 outline-4 outline-cyan-700" :disabled="botonBloqueado" type="submit">Iniciar sesión</button>

        </form>
        <p class="base-p mt-3 md:mt-5 font-semibold text-center mx-auto w-2/3 text-red-600"
            :style="{ block: intentos < 3 }">{{ mensaje }}</p>
        
        <p class="text-gray-600 text-sm mt-2">
            ¿Olvidó su contraseña?
            <router-link to="/solicitud-recuperar-cuenta">
                <span class="text-sky-600 font-medium underline">Haga click aquí</span>
            </router-link>
        </p>
    </div>
</template>

<script setup>
import api from '../axios'
import { useRouter } from 'vue-router'
import { ref, onMounted } from 'vue'
import hiddenIco from '../assets/icons/hidden-icon.ico'
import visibleIco from '../assets/icons/visible-icon.ico'
import { useUserStore } from '../stores/userStore.js'
const userStore = useUserStore()
const router = useRouter()
const username = ref('')
const password = ref('')
const mensaje = ref('')
const intentos = ref(3)
const botonBloqueado = ref(false)
const verContrasena = ref(false)
const tiempoRestante = ref(0)
let intervaloCuentaRegresiva = null
const segundosEspera = 30000
function iniciarCuentaRegresiva(duracionMs) {
    tiempoRestante.value = Math.ceil(duracionMs / 1000)
    intervaloCuentaRegresiva = setInterval(() => {
        tiempoRestante.value--
        if (tiempoRestante.value <= 0) {
            clearInterval(intervaloCuentaRegresiva)
            intentos.value = 3
            botonBloqueado.value = false
            mensaje.value = ''
            guardarEstado()
        } else {
            mensaje.value = `Has agotado tus intentos. Espere ${tiempoRestante.value} segundo(s)`
        }
    }, 1000)
}

function guardarEstado() {
    localStorage.setItem('login_intentos', intentos.value.toString())
    if (botonBloqueado.value) {
        localStorage.setItem('login_bloqueado_hasta', (Date.now() + segundosEspera).toString())
    } else {
        localStorage.removeItem('login_bloqueado_hasta')
    }
}

onMounted(() => {
    const intentosGuardados = localStorage.getItem('login_intentos')
    const bloqueoHasta = localStorage.getItem('login_bloqueado_hasta')
    if (intentosGuardados !== null) {
        intentos.value = parseInt(intentosGuardados)
    }
    if (bloqueoHasta) {
        const tiempoRestante = parseInt(bloqueoHasta) - Date.now()
        if (tiempoRestante > 0) {
            botonBloqueado.value = true
            iniciarCuentaRegresiva(tiempoRestante)
            setTimeout(() => {
                intentos.value = 3
                botonBloqueado.value = false
                mensaje.value = ''
                guardarEstado()
            }, tiempoRestante)
        } else {
            intentos.value = 3
            botonBloqueado.value = false
            mensaje.value = ''
            guardarEstado()
        }
    }
})

async function handleLogin() {
    if (botonBloqueado.value) return
    try {
        const response = await api.post('/usuarios/auth/login/', {
            username: username.value,
            password: password.value
        })
        const access_token = response.data.access
        const refresh_token = response.data.refresh
        if (!access_token || !refresh_token) {
            return
        }
        localStorage.setItem('access_token', access_token)
        localStorage.setItem('refresh_token', refresh_token)
        api.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
        localStorage.removeItem('login_intentos')
        localStorage.removeItem('login_bloqueado_hasta')
        userStore.setUserData(response.data)
        router.push({ name: 'dashboard' })
    } catch (error) {
        intentos.value--;
        guardarEstado();
        if (intentos.value === 0) {
            botonBloqueado.value = true
            guardarEstado()
            iniciarCuentaRegresiva(segundosEspera)
            setTimeout(() => {
                intentos.value = 3
                botonBloqueado.value = false
                mensaje.value = ''
                guardarEstado()
            }, segundosEspera)
        } else {
            mensaje.value = `Usuario o contraseña incorrectos. Le quedan ${intentos.value} intento(s)`
        }
    }
}
</script>