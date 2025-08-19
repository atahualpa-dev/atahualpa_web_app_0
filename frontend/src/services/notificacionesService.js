import api from "../axios";

const getGlobalEmails = async (page =1 , search = null, extraFilters = {}) => {
    const pageSize = 20;
    let results = null;
    try{
        let url = `/notificaciones/global-emails/?page=${page}`;
        if(search){
            url += `&search=${encodeURIComponent(search)}`;
        }
        if(extraFilters){
            Object.keys(extraFilters).forEach(key => {
                url += `&${key}=${encodeURIComponent(extraFilters[key])}`;
            });
        }
        const response = await api.get(url);
        if(response.status !== 200){
            throw new Error("Fallo al obtener emails globales");
        }
        const emails = Array.isArray(response.data.results)
            ? response.data.results.filter((e) => e)
            : [];
        const count = response.data.count || 0;
        const totalPages = Math.max(1, Math.ceil(count / pageSize));
        results = {
            emails,
            count,
            totalPages,
            success: true,
        };
    }catch(error){
        console.error("Error al obtener emails globales:", error);
    }
    return results || { emails: [], count: 0, totalPages: 1, success: false };
}


const notificacionesService = {
    getGlobalEmails,
}
export default notificacionesService;