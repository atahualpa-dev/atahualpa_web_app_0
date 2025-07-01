import api from "../axios.js";
const createPeriodoLectivo = async (periodoLectivoData) => {
    let result = false;
    try{
        const response = await api.post("/academico/periodos_lectivos/", periodoLectivoData);
        if (response.status !== 201){
            throw new Error("Failed to create periodo lectivo");
        }
        result = true;
    }
    catch(error){
        console.error("Error creating periodo lectivo:", error);
    }
    return result;
};

const existsPeriodoLectivo = async (name) =>{
    let result = false;
    try{
        const response = await api.post("academico/periodos_lectivos/exists/", { nombre:name });
        if (response.status !== 200){
            throw new Error("Fallo al verificar la existencia del periodo lectivo");
        }else{
            result = response.data.exists;
        }
    }catch(error){
        console.error("Error al verificar la existencia del periodo lectivo:", error)
    }
    return result;
};

const periodoLectivoService = {
    createPeriodoLectivo,
    existsPeriodoLectivo
};

export default periodoLectivoService;