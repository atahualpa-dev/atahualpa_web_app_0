<template>
    <div class="w-full h-full mx-auto p-0 m-0 justify-center">
        <div>
            <SideBarView />
        </div>
        <main class="md:fixed inset-0 md:ml-[25%] lg:ml-[20%] p-4 overflow-y-auto">
            <h2 class="base-h2 text-lg mt-2 md:text-xl text-center capitalize p-1 md:p-2 bg-blanco mx-auto w-4/5 rounded-md border-4 border-b-azul-oscuro">
                Registros académicos
            </h2>
            <div id="secciones-links" class="flex flex-col gap-y-5 gap-x-3 items-start justify-center px-5 md:px-10 py-5 mt-3 xl:grid xl:grid-cols-2 3xl:grid-cols-3">
                <section 
                    v-for="(section, index) in sections" 
                    :key="index"
                    class="w-full bg-blanco rounded-lg p-5 border-2 border-gray-300">
                    <h3 class="text-base md:text-lg font-medium capitalize border-b-2 border-gray-300 text-gray-700">{{ section.title }}:</h3>
                    <div id="cards" class="flex flex-wrap gap-4 md:mt-5">
                        <router-link
                            v-for="(card, cardIndex) in section.cards" 
                            :key="cardIndex"
                            :to="card.url"
                            class="shadow-md hover:translate-y-[-2px] rounded-lg bg-blanco
                            transition-all duration-200 ease-in-out flex flex-col items-start gap-1 mt-2
                            w-full sm:w-2/5 hover:border-2 hover:border-gray-300">
                            <span  class="w-full h-6 rounded-t-lg" :style="{ backgroundColor: card.color }"></span>
                            <p class="text-left text-gray-700 text-sm px-2 rounded-b-lg capitalize bg-blanco w-full font-medium">
                                {{ card.name }}
                            </p>
                            <p class="text-xs text-gray-600 mt-2 px-2 pb-2 text-left">{{ card.description }}</p>
                        </router-link>
                    </div>
                </section>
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
                { name: "docentes", url: "/docentes" , description:"Información de docentes"},
                { name: "relaciones laborales", url: "/relaciones", description: "Tipos de contrato" },
                { name: "funciones", url: "/funciones", description:"Tipos de roles y responsabilidades de la institución" },
            ]
        },
        {
            title: "información de estudiantes y representantes",
            cards: [
                { name: "estudiantes", url: "/estudiantes", description:"Gestión de alumnos" },
                { name: "representantes", url: "/representantes", description:"Información de padres de familia/tutores legales" },
            ]
        },
        {
            title: "estructura académica y curricular",
            cards: [
                { name: "asignaturas", url: "/asignaturas", description: "Planificación de asignaturas" },
                { name: "cursos", url: "/cursos" , description: "Programación académica de subniveles"},
                { name: "planes de estudio", url: "/", description:"Currículo nacional" },
                { name: "grados y paralelos", url: "/" , description: "Organización de grupos y alumnos"},
            ]
        }
    ]);

    const getRandomColor = () => {
        const randomColor = Math.floor(Math.random() * 16777215).toString(16);
        return `#${randomColor.padStart(6, '0')}`;
    }
    onMounted (() =>{
        sections.value.forEach((section) => {
            section.cards.forEach((card) => {
                card.color = getRandomColor();
            });
        });
    });
    
</script>

<style scoped>
</style>