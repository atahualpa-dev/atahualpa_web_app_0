<template>
    <div>
        <table class="overflow-x-auto w-full">
            <thead>
                <tr class="text-xs">
                    <th>Docente</th>
                    <th>Especialidad</th>
                    <th>Asignatura</th>
                    <th v-for="grado in grados" v-if="grados">{{`${grado.curso.nombre} ${grado.paralelo}`}}</th>
                </tr>
            </thead>
        </table>
    </div>
</template>

<script setup>
import {ref, onMounted} from 'vue';
import gradoService from '../services/gradoService.js';
const grados = ref(null);
const resumenDocentes = ref(null);
const horariosPorGrados = ref(null);
const periodosDocentesPorGrado = ref(null);

const props = defineProps({
    data: {
        type: Object,
        required: true
    },
    periodoLectivo: {
        type: Object,
        required:true
    }
});

onMounted( async () =>{
    grados.value = await gradoService.getGradosByPeriodoLectivo(props.periodoLectivo.id);
    resumenDocentes.value = props.data.resumen_docentes;
    horariosPorGrados.value = props.data.horarios_por_grados;
    periodosDocentesPorGrado.value = props.data.periodos_docentes_por_grado;
})



</script>