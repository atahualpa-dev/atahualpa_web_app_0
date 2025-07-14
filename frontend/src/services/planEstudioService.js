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

const planEstudioService = {
  createPlanEstudio,
  updatePlanEstudio,
  deletePlanEstudio,
};

export default planEstudioService;
