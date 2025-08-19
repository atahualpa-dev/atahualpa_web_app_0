import api from "../axios";

const getGlobalEmails = async (page = 1, search = null, extraFilters = {}) => {
    const pageSize = 20;
    let results = null;
    try {
        let url = `/notificaciones/global-emails/?page=${page}`;
        if (search) {
            url += `&search=${encodeURIComponent(search)}`;
        }
        if (extraFilters) {
            Object.keys(extraFilters).forEach((key) => {
                url += `&${key}=${encodeURIComponent(extraFilters[key])}`;
            });
        }
        const response = await api.get(url);
        if (response.status !== 200) {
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
    } catch (error) {
        console.error("Error al obtener emails globales:", error);
    }
    return results || { emails: [], count: 0, totalPages: 1, success: false };
};

const createNotificacion = async (data) => {
    console.log("📤 Data to send:", data);
    let result = false;
    try {
        const formData = new FormData();
        formData.append("tipo", data.tipo || 'INTERNO');
        formData.append("asunto", data.asunto || '');
        formData.append("mensaje", data.mensaje || '');
        formData.append("periodo_lectivo", data.periodo_lectivo?.toString() || '');
        
        // Destinatarios internos - enviar como string separada por comas
        if (data.destinatarios_internos && Array.isArray(data.destinatarios_internos) && data.destinatarios_internos.length > 0) {
            const idsString = data.destinatarios_internos.map(id => id.toString()).join(',');
            formData.append("destinatarios_internos", idsString);
            console.log("📧 Destinatarios internos:", idsString);
        }
        
        // Destinatarios externos - enviar como string separada por comas
        if (data.destinatarios_externos && Array.isArray(data.destinatarios_externos) && data.destinatarios_externos.length > 0) {
            const emailsString = data.destinatarios_externos.join(',');
            formData.append("destinatarios_externos", emailsString);
            console.log("📧 Destinatarios externos:", emailsString);
        }
        
        // Archivo
        if (data.archivo && data.archivo instanceof File) {
            formData.append("archivo", data.archivo);
            console.log("📎 Archivo:", data.archivo.name);
        }

        // Debug: ver qué se está enviando
        console.log("📦 FormData contents:");
        for (let [key, value] of formData.entries()) {
            console.log(`${key}:`, value);
        }

        const response = await api.post("/notificaciones/", formData, {
            headers: {
                "Content-Type": "multipart/form-data",
            },
        });
        
        if (response.status === 201 || response.status === 200) {
            result = true;
            console.log("✅ Notificación creada exitosamente");
        } else {
            console.error("❌ Fallo al crear notificación:", response.data);
        }
    } catch (error) {
        console.error("❌ Error al crear notificación:", error);
        if (error.response) {
            console.error("📋 Detalles del error:", error.response.data);
        }
    }
    return result;
};

const notificacionesService = {
    getGlobalEmails,
    createNotificacion,
};
export default notificacionesService;
