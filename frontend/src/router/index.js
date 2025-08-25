import { createRouter, createWebHistory } from "vue-router";
import DashboardView from "../views/DashboardView.vue";
import LoginView from "../views/LoginView.vue";
import GestionUsuariosView from "../views/GestionUsuariosView.vue";
import RegistrosView from "../views/RegistrosView.vue";
import DocentesView from "../views/DocentesView.vue";
import EstudiantesView from "../views/EstudiantesView.vue";
import FuncionesView from "../views/FuncionesView.vue";
import EspecialidadesView from "../views/EspecialidadesView.vue";
import ActividadesComplementariasView from "../views/ActividadesComplementariasView.vue";
import RelacionesView from "../views/RelacionesView.vue";
import RepresentantesView from "../views/RepresentantesView.vue";
import GestionPeriodosLectivosView from "../views/GestionPeriodosLectivosView.vue";
import AsignaturasView from "../views/AsignaturasView.vue";
import CursosView from "../views/CursosView.vue";
import JornadasView from "../views/JornadasView.vue";
import PlanesEstudioView from "../views/PlanesEstudioView.vue";
import FormularioPlanesEstudios from "../components/planes_estudios/FormularioPlanesEstudios.vue";
import CursoGradoView from "../views/CursoGradoView.vue";
import SolicitudRecuperacionCuenta from "../views/FormSolicitudRecuperacionCuenta.vue";
import SolicitudesRecuperacionView from "../views/SolicitudesRecuperacionView.vue";
import RestablecerPassword from "../views/RestablecerPassword.vue";
import HorariosDistributivosView from "../views/HorariosDistributivosView.vue";
import MiHorarioView from "../views/MiHorarioView.vue";
import AsistenciaView from "../views/AsistenciaView.vue";
import JustificacionesAsistenciaView from "../views/JustificacionesAsistenciaView.vue";
import HistorialAsistenciaView from "../views/HistorialAsistenciaView.vue";
import NotificacionesView from "../views/NotificacionesView.vue";
import api from '../axios.js'

const routes = [
    { path: '/', redirect: '/login' },
    { path: '/login', name: 'login', component: LoginView, meta:{title: 'Login - Atahualpa EDU'} },
    { path: '/inicio', name: 'inicio', component: DashboardView, meta: { requiresAuth: true, title: 'Inicio - Atahualpa EDU' } },
    { path: '/gestion-usuarios', name: 'gestion', component: GestionUsuariosView, meta: { requiresAuth: true, title: 'Gestión de Usuarios - Atahualpa EDU' } },
    { path: '/registros-academicos', name:'registros', component: RegistrosView, meta: { requiresAuth: true, title: 'Registros Academicos - Atahualpa EDU' } },
    { path: '/docentes', name: 'docentes', component: DocentesView, meta: { requiresAuth: true, title: 'Docentes - Atahualpa EDU' } },
    { path: '/estudiantes', name: 'estudiantes', component: EstudiantesView, meta: { requiresAuth: true, title: 'Estudiantes - Atahualpa EDU' } },
    { path: '/funciones', name: 'funciones', component: FuncionesView, meta: { requiresAuth: true, title: 'Funciones Docentes - Atahualpa EDU' } },
    { path: '/especialidades', name: 'especialidades', component: EspecialidadesView, meta: { requiresAuth: true, title: 'Especialidades Docentes - Atahualpa EDU' } },
    { path: '//actividades_complementarias', name: 'actividades_complementarias', component: ActividadesComplementariasView, meta: { requiresAuth: true, title: 'Actividades Complementarias Docentes - Atahualpa EDU' } },
    { path: '/relaciones', name: 'relaciones', component: RelacionesView, meta: { requiresAuth: true, title: 'Relaciones - Atahualpa EDU' } },
    { path: '/representantes', name: 'representantes', component: RepresentantesView, meta: { requiresAuth: true, title: 'Representantes - Atahualpa EDU' } },
    { path: '/gestion-periodos-lectivos', name:'periodos', component: GestionPeriodosLectivosView, meta: { requiresAuth: true, title: 'Periodos Lectivos - Atahualpa EDU' } }, ,
    { path: '/asignaturas', name: 'asignaturas', component: AsignaturasView, meta: { requiresAuth: true, title: 'Asignaturas - Atahualpa EDU' } },
    { path: '/cursos', name: 'cursos', component: CursosView, meta: { requiresAuth: true, title: 'Cursos - Atahualpa EDU' } },
    { path: '/jornadas', name: 'jornadas', component: JornadasView, meta: { requiresAuth: true, title: 'Jornadas - Atahualpa EDU' } },
    { path: '/planes-estudio', name: 'planes', component: PlanesEstudioView, meta: { requiresAuth: true, title: 'Planes de Estudio - Atahualpa EDU' } },
    { path: '/formulario-planes-estudio', 
        name: 'form-planes-estudio', 
        component: FormularioPlanesEstudios, 
        meta: { requiresAuth: true, title: 'Formulario Planes de Estudio - Atahualpa EDU' },
        props: route => ({
            mode: route.query.mode || 'create',
            id: route.query.id ? Number(route.query.id) : null,
        })
    },
    {path: '/cursos-paralelos', name:'cursos-paralelos', component: CursoGradoView , meta: { requiresAuth: true, title: ' Cursos y Paralelos - Atahualpa EDU' }},
    {path: '/solicitud-recuperar-cuenta', name:'recuperar-cuenta', component: SolicitudRecuperacionCuenta,meta:{title: ' Solicitud de Recuperación de Cuenta - Atahualpa EDU'} },
    {path: '/gestion-solicitudes-recuperacion', name:'gestion-solicitudes-recuperacion', component: SolicitudesRecuperacionView, meta: { requiresAuth: true, title: 'Gestión de Solicitudes de Recuperación de Cuenta - Atahualpa EDU' }},
    {path: '/restablecer-password', name:'restablecer-password', component: RestablecerPassword, meta: { title: 'Restablecer Contraseña - Atahualpa EDU' }},
    {path: '/horarios-distributivos', name:'horarios-distributivos', component: HorariosDistributivosView, meta: { requiresAuth: true, title: 'Horarios Distributivos - Atahualpa EDU' }},
    {path: '/mi-horario', name:'mi-horario', component: MiHorarioView, meta: { requiresAuth: true, title: 'Mi Horario - Atahualpa EDU' }},
    {path: '/asistencia', name:'asistencia', component: AsistenciaView, meta: { requiresAuth: true, title: 'Asistencia Estudiantil - Atahualpa EDU' }},
    {path: '/historial-asistencia', name:'historial-asistencia', component: HistorialAsistenciaView, meta: { requiresAuth: true, title: 'Historial Asistencia Estudiantil - Atahualpa EDU' }},
    {path: '/justificaciones-asistencia', name:'justificaciones-asistencia', component: JustificacionesAsistenciaView, meta: { requiresAuth: true, title: 'Justificaciones de Asistencia - Atahualpa EDU' }},
    {path: '/notificaciones', name:'notificaciones', component: NotificacionesView, meta: { requiresAuth: true, title: 'Notificaciones - Atahualpa EDU' } },
]

const router = createRouter({
    history: createWebHistory(),
    routes,
})

router.beforeEach(async (to, from, next) => {
    const requiresAuth = to.matched.some(record => record.meta.requiresAuth);
    const accessToken = localStorage.getItem('access_token');
    const refreshToken = localStorage.getItem('refresh_token');
    document.title = to.meta.title ? to.meta.title : 'Atahualpa EDU';
    if (to.name === 'login') {
        if (accessToken) {
            try {
                await api.post('/usuarios/auth/verify/', { token: accessToken });
                return next({ name: 'inicio' });
            } catch (error) {
                localStorage.clear();
                return next();
            }
        }
        return next();
    }

    if (requiresAuth) {
        if (!accessToken) {
            return next({ name: 'login' });
        }
        
        try {
            await api.post('/usuarios/auth/verify/', { token: accessToken });
            return next();
        } catch (error) {
            if (refreshToken) {
                try {
                    delete api.defaults.headers.common['Authorization'];
                    const response = await api.post('/usuarios/auth/refresh/', { 
                        refresh: refreshToken 
                    });
                    
                    const newAccess = response.data.access;
                    localStorage.setItem('access_token', newAccess);
                    api.defaults.headers.common['Authorization'] = `Bearer ${newAccess}`;
                    return next();
                } catch (refreshError) {
                    localStorage.clear();
                    return next({ name: 'login' });
                }
            } else {
                localStorage.clear();
                return next({ name: 'login' });
            }
        }
    }
    
    return next();
});


export default router