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

const getSolicitudesCount = async() =>{
    let count = 0;
    try{
        const response = await api.get("usuarios/solicitudes-recuperacion-cuenta/count");
        if(response.status !== 200) throw new Error("Fallo al obtener la cantidad de solicitudes de recuperación de cuenta");
        count = response.data.count;
    }catch(error){
        console.error("Error al obtener la cantidad de solicitudes de recuperación de cuenta:", error);
    }
    return count;
}

const getSolicitudes = async (page=1, search=null) =>{
    const pageSize = 20;
    let results = null;
    try{
        let url = `/usuarios/solicitudes-recuperacion-cuenta/?page=${page}`;
        if(search) url += `&search=${encodeURIComponent(search)}`;
        const response = await api.get(url);
        if (response.status !== 200){
            throw new Error("Fallo al obtener las solicitudes de recuperación de cuenta");
        }
        const solicitudes = Array.isArray(response.data.results) 
        ? response.data.results 
        : [];
        const count = response.data.count || 0;
        const totalPages = Math.max(1, Math.ceil(count / pageSize));
        results = {
            solicitudes,
            count,
            totalPages,
            success: true,
        };
    }catch(error){
        console.error("Error al obtener las solicitudes de recuperación de cuenta:", error);
    }
    return results || { solicitudes: [], count: 0, totalPages: 1, success: false };
}

const handleSolicitud = async(solicitudData) =>{
    let result = null;
    try{
        const response = await api.post('/usuarios/aprobar-solicitud-recuperacion-cuenta/', solicitudData);
        if (response.status !== 200) {
            throw new Error("Fallo al manejar la solicitud de recuperación de cuenta");
        }
        result = {estadoSolicitud: response.data, error: false};
    }catch(error){
        console.error("Error al manejar la solicitud de recuperación de cuenta:", error);
    }
    return result || {estadoSolicitud: null, error: true};
}
const resetPassword = async(tokenReinicio, newPassword) =>{
    let result = false;
    try{
        const response = await api.post('/usuarios/restablecer-contrasena/', {
            token: tokenReinicio, 
            new_password: newPassword
        });
        if (response.status !== 200) {
            throw new Error("Fallo al manejar la solicitud de recuperación de cuenta");
        }
        result = true;
    }catch(error){
        console.error("Error al manejar la solicitud de recuperación de cuenta:", error);
    }
    return result;
}

const deleteSolicitud = async (solicitudId) =>{
    let result = false
    try{
        const response = await api.delete(`/usuarios/solicitudes-recuperacion-cuenta/${solicitudId}`);
        if (response.status !== 204){
            throw new Error("Fallo al manejar la solicitud de recuperación de cuenta");
        }
        result = true
    }catch(error){
        console.error("Error al manejar la solicitud de recuperación de cuenta:", error);
    }
    return result
}

const solicitudRecuperacionCuentaService = {
    createSolicitud,
    getSolicitudesCount,
    getSolicitudes,
    handleSolicitud,
    resetPassword,
    deleteSolicitud
}
export default solicitudRecuperacionCuentaService;