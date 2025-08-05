import api from "../axios.js";

const createAsignatura = async (asignaturaData) => {
  let result = false;
  try {
    const response = await api.post("/academico/asignaturas/", asignaturaData);
    if (response.status !== 201) {
      throw new Error("Fallo al crear la asignatura");
    }
    result = true;
  } catch (error) {
    console.error("Error al crear asignatura:", error);
  }
  return result;
};

const updateAsignatura = async (id, asignaturaData) => {
  let result = false;
  try {
    const response = await api.put(`/academico/asignaturas/${id}/`, asignaturaData);
    if (response.status !== 200) {
      throw new Error("Fallo al actualizar la asignatura");
    }
    result = true;
  } catch (error) {
    console.error("Error al actualizar asignatura:", error);
  }
  return result;
};

const deleteAsignatura = async (id) => {
  let result = false;
  try {
    const response = await api.delete(`/academico/asignaturas/${id}/`);
    if (response.status !== 204) {
      throw new Error("Fallo al eliminar la asignatura");
    }
    result = true;
  } catch (error) {
    console.error("Error al eliminar asignatura:", error);
  }
  return result;
};

const existsAsignatura = async (nombre, id = null) => {
  let result = false;
  try {
    const response = await api.post("/academico/asignaturas/exists/", {
      nombre: nombre,
      asignatura_id: id,
    });
    if (response.status !== 200) {
      throw new Error("Fallo al verificar existencia de la asignatura");
    } else {
      result = response.data.exists;
    }
  } catch (error) {
    console.error("Error al verificar existencia de asignatura:", error);
  }
  return result;
};

const getAsignaturas = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  let results = null;
  try {
    let url = `/academico/asignaturas/?page=${page}`;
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
      throw new Error("Fallo al obtener asignaturas");
    }
    const asignaturas = Array.isArray(response.data.results)
      ? response.data.results.filter((a) => a)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));
    results = {
      asignaturas,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error("Error al obtener asignaturas:", error);
  }
  return results || { asignaturas: [], count: 0, totalPages: 1, success: false };
};

const getAsignaturasByIds = async (list) =>{
  let results = null;
  if (!list) return []
  try{
    const response = await api.post('/academico/asignaturas/get_asignaturas_by_ids/', {asignatura_ids: list});
    if(response.status !== 200) throw new Error("Fallo al obtener asignaturas");
    results = response.data;
  }catch(error){
    console.error("Error al obtener asignaturas:", error);
  }
  return results || []
}

const getAsignaturaById = async (id) => {
  try {
    const response = await api.get(`/academico/asignaturas/${id}/`);
    if (response.status !== 200) throw new Error("Fallo al obtener asignatura");
    return response.data;
  } catch (error) {
    console.error("Error al obtener asignatura:", error);
    return null;
  }
};
  
const asignaturaService = {
  createAsignatura,
  updateAsignatura,
  deleteAsignatura,
  existsAsignatura,
  getAsignaturas,
  getAsignaturasByIds,
  getAsignaturaById
};

export default asignaturaService;
