import api from "../axios";

const createSolicitud = async (email) => {
    let result = false;
    try {
        const response = await api.post("usuarios/solicitudes-recuperacion-cuenta/", { email });
        if (response.status !== 201) throw new Error("Fallo al crear la solicitud de recuperación de cuenta");
        result = true;    
        console.log(response.data);
    } catch (error) {
        console.error("Error al crear la solicitud de recuperación de cuenta:", error);
        if(error.response.status === 400) return false;
    }
    return result;
}



const solicitudRecuperacionCuentaService = {
    createSolicitud
}
export default solicitudRecuperacionCuentaService;