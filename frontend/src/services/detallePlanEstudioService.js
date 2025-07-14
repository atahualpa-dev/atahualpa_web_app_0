import api from "../axios.js";

const createDetallePlanEstudio = async (detalleData) => {
  try {
    const response = await api.post("/academico/detalles_plan_estudio/", detalleData);
    if (response.status !== 201) {
      throw new Error("Fallo al crear el detalle");
    }
    return {
      success: true,
      detalle: response.data, // incluye los campos *_detalle
    };
  } catch (error) {
    console.error("Error al crear detalle del plan de estudio:", error);
    return { success: false, detalle: null };
  }
};

const updateDetallePlanEstudio = async (id, detalleData) => {
  try {
    const response = await api.put(`/academico/detalles_plan_estudio/${id}/`, detalleData);
    if (response.status !== 200) {
      throw new Error("Fallo al actualizar el detalle");
    }
    return {
      success: true,
      detalle: response.data,
    };
  } catch (error) {
    console.error("Error al actualizar detalle del plan de estudio:", error);
    return { success: false, detalle: null };
  }
};

const deleteDetallePlanEstudio = async (id) => {
  try {
    const response = await api.delete(`/academico/detalles_plan_estudio/${id}/`);
    if (response.status !== 204) {
      throw new Error("Fallo al eliminar el detalle");
    }
    return true;
  } catch (error) {
    console.error("Error al eliminar detalle del plan de estudio:", error);
    return false;
  }
};

const deleteDetallesByPlan = async (planEstudioId) => {
    let result = false;
    try{
        const response = await api.post("/academico/detalles_plan_estudio/delete_detalles_by_plan/", {
            plan_estudio: planEstudioId
        });
        if (response.status !== 204) {
            throw new Error("Fallo al eliminar los detalles del plan de estudio");
        }
        result = true;
    }catch (error) {
        console.error("Error al eliminar detalles del plan de estudio:", error);
    }
    return result;
}

const detallePlanEstudioService = {
  createDetallePlanEstudio,
  updateDetallePlanEstudio,
  deleteDetallePlanEstudio,
  deleteDetallesByPlan,
};

export default detallePlanEstudioService;
