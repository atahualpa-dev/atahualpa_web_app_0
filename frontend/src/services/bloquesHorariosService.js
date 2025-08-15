import api from "../axios";

const getBloquesHorarios = async () =>{
    let results = null;
    try{
        const response = await api.get('/horarios/bloques-horarios/all');
        if(response.status !== 200){
            throw new Error("Fallo al obtener los bloques de horarios");
        }
        results = response.data;
    }catch(error){
        console.error("Error al obtener los bloques de horarios:", error);
    }
    return results || [];
}

const getBloquesHorariosByGrado = async (gradoId) =>{
    let results = null;
    try{
        const response = await api.post(`/horarios/bloques-horarios/por-grado/`, {
            grado_id: gradoId
        });
        if(response.status !== 200){
            throw new Error("Fallo al obtener los bloques de horarios por grado");
        }
        results = response.data;
    }catch(error){
        console.error("Error al obtener los bloques de horarios por grado:", error);
    }
    return results || [];
}


const bloquesHorariosService = {
    getBloquesHorarios,
    getBloquesHorariosByGrado
}

export default bloquesHorariosService;