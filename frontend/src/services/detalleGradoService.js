import api from "../axios.js";

const createDetalleGrado = async (detalleData) => {
  try {
    const response = await api.post("/academico/detalles_grado/", detalleData);
    if (response.status !== 201) throw new Error("Fallo al crear el detalle del grado");
    return { success: true, detalle: response.data };
  } catch (error) {
    console.error("Error al crear detalle del grado:", error);
    return { success: false, detalle: null };
  }
};

const updateDetalleGrado = async (id, detalleData) => {
  try {
    const response = await api.put(`/academico/detalles_grado/${id}/`, detalleData);
    if (response.status !== 200) throw new Error("Fallo al actualizar el detalle");
    return { success: true, detalle: response.data };
  } catch (error) {
    console.error("Error al actualizar detalle del grado:", error);
    return { success: false, detalle: null };
  }
};

const deleteDetalleGrado = async (id) => {
  try {
    const response = await api.delete(`/academico/detalles_grado/${id}/`);
    if (response.status !== 204) throw new Error("Fallo al eliminar el detalle");
    return true;
  } catch (error) {
    console.error("Error al eliminar detalle del grado:", error);
    return false;
  }
};

const deleteDetallesByGrado = async (gradoId) => {
  try {
    const response = await api.post("/academico/detalles_grado/delete_detalles_by_grado/", { grado_id: gradoId });
    if (response.status !== 204) throw new Error("Fallo al eliminar los detalles del grado");
    return true;
  } catch (error) {
    console.error("Error al eliminar detalles del grado:", error);
    return false;
  }
};

const detalleGradoService = {
  createDetalleGrado,
  updateDetalleGrado,
  deleteDetalleGrado,
  deleteDetallesByGrado
};

export default detalleGradoService;
