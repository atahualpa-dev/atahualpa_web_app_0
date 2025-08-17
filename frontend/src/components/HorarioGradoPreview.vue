<template>
    <div class="bg-white border border-gray-200 rounded-xl shadow-xl w-full max-w-4xl max-h-[90vh] overflow-y-auto">
        <div class="sticky top-0 bg-white z-10 border-b border-gray-200 px-6 py-4 flex justify-between items-center">
            <h3 class="text-lg font-semibold text-gray-800">
                Horario - {{ gradoData.detalle_grado.curso.nombre }} {{ gradoData.detalle_grado.paralelo }}
            </h3>
            <button @click="closeForm" class="text-gray-500 text-2xl hover:text-gray-700">&times;</button>
        </div>
        <section class="px-4 py-2 overflow-x-auto md:overflow-x-hidden">
            <table class="min-w-full border border-gray-300">
                <thead class="bg-gray-100">
                    <tr>
                        <th class="py-3 px-4 border border-gray-300 font-medium">Hora</th>
                        <th v-for="dia in dias" :key="dia" class="py-3 px-4 border border-gray-300 font-medium">
                            {{ formatDia(dia) }}
                        </th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="hora in horasFiltradas" :key="hora" class="hover:bg-gray-50">
                        <td class="py-3 px-4 border border-gray-300 text-center bg-gray-50 font-medium">
                            {{ formatHora(hora) }}
                        </td>
                        <td v-for="dia in dias" :key="`${hora}-${dia}`"
                            class="p-2 border border-gray-300 min-h-[80px] min-w-[150px]">
                            <div v-for="evento in getEventos(hora, dia)" :key="evento.id"
                                class="mb-1 last:mb-0 bg-blue-50 border-l-4 border-blue-500 p-2 rounded">
                                <p class="font-medium text-sm text-blue-800">{{ evento.asignatura }}</p>
                                <p class="text-sm text-blue-600">{{ evento.docente }}</p>
                                <p class="text-xs text-gray-500 mt-1">
                                    {{ formatHora(evento.hora_inicio) }} - {{ formatHora(evento.hora_fin) }}
                                </p>
                            </div>
                        </td>
                    </tr>
                </tbody>
            </table>
        </section>
    </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import docentes from '../services/docentes';
import asignaturaService from '../services/asignaturaService';
import bloquesHorariosService from '../services/bloquesHorariosService';

const props = defineProps({
    gradoData: { type: Object, required: true }
});

const docentesDetalle = ref([]);
const asignaturasDetalle = ref([]);
const emit = defineEmits(['close']);
const dias = ['LUNES', 'MARTES', 'MIÉRCOLES', 'JUEVES', 'VIERNES'];
const bloquesHorariosDetalle  = ref([]);

const formatDia = (dia) => {
    const diasMap = {
        'LUNES': 'Lunes',
        'MARTES': 'Martes',
        'MIÉRCOLES': 'Miércoles',
        'JUEVES': 'Jueves',
        'VIERNES': 'Viernes'
    };
    return diasMap[dia] || dia;
};

const formatHora = (hora) => {
    return hora.split(':').slice(0, 2).join(':');
};

const horasUnicas = computed(() => {
    return [...new Set(bloquesHorariosDetalle.value.map(b => b.hora_inicio))];
});

const eventosCombinados = computed(() => {
    return props.gradoData.horarios.map(h => {
        const bloque = bloquesHorariosDetalle.value.find(b => b.id === h.bloque_horario) || {};
        const docente = docentesDetalle.value.find(d => d.id === h.docente);
        const asignatura = asignaturasDetalle.value.find(a => a.id === h.asignatura);
        return {
            ...h,
            ...bloque,
            docente: docente ? `${docente.primer_nombre} ${docente.apellido_paterno}` : '',
            asignatura: asignatura ? asignatura.nombre : '',
            id: `${h.bloque_horario}-${h.asignatura}-${h.docente}`
        };
    });
});


const getEventos = (hora, dia) => {
    return eventosCombinados.value.filter(e =>
        e.hora_inicio === hora && e.dia === dia
    );
};

const horasFiltradas = computed(() => {
    return horasUnicas.value.filter(hora =>
        dias.some(dia => getEventos(hora, dia).length > 0)
    );
});

const setDocentesDetails = async () => {
    const docentesIds = new Set();
    props.gradoData.horarios.forEach(h => {
        docentesIds.add(h.docente);
    });
    docentesDetalle.value = await docentes.getDocentesByIds(Array.from(docentesIds));
};

const setAsignaturasDetails = async () => {
    const asignaturasIds = new Set();
    props.gradoData.horarios.forEach(h => {
        asignaturasIds.add(h.asignatura);
    });
    asignaturasDetalle.value = await asignaturaService.getAsignaturasByIds(Array.from(asignaturasIds));
};

const setBloquesHorarios = async () => {
    if (props.gradoData && props.gradoData.detalle_grado) {
        bloquesHorariosDetalle.value = await bloquesHorariosService.getBloquesHorariosByGrado(props.gradoData.detalle_grado.id);
    }
};

onMounted(async () => {
    await setDocentesDetails();
    await setAsignaturasDetails();
    await setBloquesHorarios();
});

const closeForm = () => emit('close');
</script>

<style scoped>
table {
    min-width: 800px;
}
td {
    vertical-align: top;
}
</style>
