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

const periodoLectivoService = {
    createPeriodoLectivo
};

export default periodoLectivoService;