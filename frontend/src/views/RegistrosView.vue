<template>
    <div class="w-full h-full mx-auto p-0 m-0">
        <div>
            <SideBarView />
        </div>
        <main class="flex-1 md:ml-[25%] lg:ml-[20%] p-4 md:p-6 overflow-y-auto">
            <div class="max-w-7xl mx-auto">
                <h2 class="base-h2 text-base mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                    Registros académicos
                </h2>
                
                <div id="secciones-links" class="grid gap-6 px-4 md:px-6 py-4 md:py-6 md:grid-cols-1 lg:grid-cols-2 3xl:grid-cols-3">
                    <section 
                        v-for="(section, index) in sections" 
                        :key="index"
                        class="bg-blanco rounded-xl p-6 border border-gray-200 shadow-sm hover:shadow-md transition-shadow duration-200">
                        <h3 class="text-lg font-semibold text-gray-600 pb-3 mb-4 border-b border-gray-200 capitalize">{{ section.title }}</h3>
                        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                            <router-link
                                v-for="(card, cardIndex) in section.cards" 
                                :key="cardIndex"
                                :to="card.url"
                                class="group rounded-lg overflow-hidden border border-gray-200 hover:border-azul-oscuro transition-all duration-200 shadow-sm hover:shadow-md">
                                <div class="h-2 w-full" :style="{ 'background-image': `linear-gradient(to right, ${card.color}, #EFEEE1)` }"></div>
                                <div class="p-4">
                                    <p class="font-medium text-sm text-gray-800 group-hover:text-azul-oscuro transition-colors duration-200 capitalize">
                                        {{ card.name }}
                                    </p>
                                    <p class="text-sm text-gray-500 mt-1">{{ card.description }}</p>
                                </div>
                            </router-link>
                        </div>
                    </section>
                </div>
            </div>
        </main>
    </div>
</template>

<script setup>
    import SideBarView from '../components/SideBarView.vue';
    import { onMounted, ref } from 'vue';
    
    const sections = ref([
        {
            title: "gestión de personal docente",
            cards: [
                { name: "docentes", url: "/docentes", description: "Información de docentes", color: "#3B82F6" },
                { name: "relaciones laborales", url: "/relaciones", description: "Tipos de contrato", color: "#10B981" },
                { name: "funciones", url: "/funciones", description: "Roles y responsabilidades", color: "#F59E0B" },
                { name: "especialidades", url: "/especialidades", description: "Tipos de especialidades", color: "#8B5CF6" },
                { name: "actividades_complementarias", url: "/actividades_complementarias", description: "Actividades complementarias registradas", color: "#14B8A6" },


            ]
        },
        {
            title: "información de estudiantes y representantes",
            cards: [
                { name: "estudiantes", url: "/estudiantes", description:"Gestión de alumnos", color: "#EF4444" },
                { name: "representantes", url: "/representantes", description:"Información de padres de familia/tutores legales", color:  "#054669" },
            ]
        },
        {
            title: "estructura académica y curricular",
            cards: [
                { name: "asignaturas", url: "/asignaturas", description: "Planificación de asignaturas", color: "#8B5CF6" },
                { name: "planes de estudio", url: "/planes-estudio", description: "Currículo nacional", color: "#F97316" },
                {name: "cursos y paralelos", url: "/cursos-paralelos", description: "Organización académica de grupos", color: "#14B8A6" },
                { name: "jornadas", url: "/jornadas", description: "Gestión de jornadas académicas", color: "#0EA5E9" }
            ]
        }
    ]);
</script>