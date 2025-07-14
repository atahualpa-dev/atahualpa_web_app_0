import api from "../axios.js";

const createPlanEstudio = async (planData) => {
  try {
    const response = await api.post("/academico/planes_estudio/", planData);
    if (response.status !== 201) {
      throw new Error("Fallo al crear el plan de estudio");
    }
    return {
      success: true,
      plan: response.data, 
    };
  } catch (error) {
    console.error("Error al crear plan de estudio:", error);
    return { success: false, plan: null };
  }
};

const updatePlanEstudio = async (id, planData) => {
  try {
    const response = await api.put(`/academico/planes_estudio/${id}/`, planData);
    if (response.status !== 200) {
      throw new Error("Fallo al actualizar el plan de estudio");
    }
    console.log(response.data);
    return {
      success: true,
      plan: response.data, 
    };
  } catch (error) {
    console.error("Error al actualizar plan de estudio:", error);
    return { success: false, plan: null };
  }
};

const deletePlanEstudio = async (id) => {
  try {
    const response = await api.delete(`/academico/planes_estudio/${id}/`);
    if (response.status !== 204) {
      throw new Error("Fallo al eliminar el plan de estudio");
    }
    return true;
  } catch (error) {
    console.error("Error al eliminar plan de estudio:", error);
    return false;
  }
};

const getPlanesEstudio = async (page = 1, search = null, pageSize = 20) => {
  let results = null;
  try {
    let url = `/academico/planes_estudio/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    const response = await api.get(url);
    if (response.status !== 200) {
      throw new Error("Fallo al obtener los planes de estudio");
    }
    const planes = Array.isArray(response.data.results)
      ? response.data.results.filter((p) => p)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));
    results = {
      planes,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error("Error al obtener planes de estudio:", error);
  }
  return results || { planes: [], count: 0, totalPages: 1, success: false };
};


const getPlanEstudioById = async (id) =>{
    let result = null;
    try {
        const response = await api.get(`/academico/planes_estudio/${id}/`);
        if (response.status !== 200) {
        throw new Error("Fallo al obtener el plan de estudio");
        }
        result = response.data;
    } catch (error) {
        console.error("Error al obtener plan de estudio por ID:", error);
    }
    return result;
}

const planEstudioService = {
  createPlanEstudio,
  updatePlanEstudio,
  deletePlanEstudio,
  getPlanesEstudio,
  getPlanEstudioById,
};

export default planEstudioService;
