import api from "../axios";

const existsHorarioDistributivo = async () => {
    let result = false
    try{
        const response = await api.post('/horarios/exists-horario-distributivo/');
        if (response.status !== 200){
            throw new Error("Fallo al verificar existencia de horario distributivo");
        }
        result = response.data.exists;
    }catch(error){
        console.error("Error al verificar existencia de horario distributivo:", error);
    }
    return result;
}

const generateNewHorario = async()=>{
    let results = null;
    try{
        const response = await api.get('/horarios/generar/');
        if(response.status !== 200){
            throw new Error("Fallo al generar nuevo horario");
        }
        results = response.data;
    }catch(error){
        console.error("Error al generar nuevo horario:", error);
    }
    return results;
}

const saveHorario = async (horarios_por_grado, periodos_docentes_por_grado) =>{
    let result = null;
    try{
        const response = await api.post('/horarios/guardar-horario/', {
            horarios_por_grado, 
            periodos_docentes_por_grado
        });
        if (response.status !== 200){
            throw new Error("Fallo al guardar horario");
        }
        result = response.data;
    }catch(error){
        console.error("Error al guardar horario:", error);
        result = error.response.data;
    }
    return result;
}

const deleteHorario = async(periodo_lectivo_id) =>{
    let result = false
    try{
        const response = await api.delete(`/horarios/borrar-horario/${periodo_lectivo_id}/`);
        if (response.status !== 204){
            throw new Error("Fallo al eliminar horario");
        }
        result = true
    }catch(error){
        console.error("Error al eliminar horario:", error);
    }
    return result;
}

const getHorarioActual = async () =>{
    let result = null;
    try{
        const response = await api.get('/horarios/horario-actual/');
        if (response.status !== 200){
            throw new Error("Fallo al obtener horario actual");
        }
        result = response.data;
    }catch(error){
        console.error("Error al obtener horario actual:", error);
    }
    return result
}

const getMiHorarioDocente = async () => {
    let result = null;
    try {
        const response = await api.get('/horarios/horario-docente/');
        if (response.status !== 200) {
            throw new Error("Fallo al obtener el horario del docente");
        }
        result = response.data;
    } catch (error) {
        console.error("Error al obtener el horario del docente:", error);
        throw error;
    }
    return result;
}

const horarioService = {
    existsHorarioDistributivo,
    generateNewHorario,
    saveHorario,
    deleteHorario,
    getHorarioActual,
    getMiHorarioDocente
}

export default horarioService;