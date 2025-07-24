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

const horarioService = {
    existsHorarioDistributivo,
    generateNewHorario
}

export default horarioService;