import api from "../axios.js";

const createGrado = async (gradoData) => {
  try {
    const response = await api.post("/academico/grados/", gradoData);
    if (response.status !== 201) throw new Error("Fallo al crear el grado");
    return { success: true, grado: response.data };
  } catch (error) {
    console.error("Error al crear grado:", error);
    return { success: false, grado: null };
  }
};

const updateGrado = async (id, gradoData) => {
  try {
    const response = await api.put(`/academico/grados/${id}/`, gradoData);
    if (response.status !== 200) throw new Error("Fallo al actualizar el grado");
    return { success: true, grado: response.data };
  } catch (error) {
    console.error("Error al actualizar grado:", error);
    return { success: false, grado: null };
  }
};

const deleteGrado = async (id) => {
  try {
    const response = await api.delete(`/academico/grados/${id}/`);
    if (response.status !== 204) throw new Error("Fallo al eliminar el grado");
    return true;
  } catch (error) {
    console.error("Error al eliminar grado:", error);
    return false;
  }
};

const getGrados = async (page = 1, search = null, pageSize = 20) => {
  let results = null;
  try {
    let url = `/academico/grados/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    const response = await api.get(url);
    if (response.status !== 200) throw new Error("Fallo al obtener los grados");
    const grados = Array.isArray(response.data.results) ? response.data.results : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));
    results = { grados, count, totalPages, success: true };
  } catch (error) {
    console.error("Error al obtener grados:", error);
  }
  return results || { grados: [], count: 0, totalPages: 1, success: false };
};

const getGradoById = async (id) => {
  try {
    const response = await api.get(`/academico/grados/${id}/`);
    if (response.status !== 200) throw new Error("Fallo al obtener el grado");
    return response.data;
  } catch (error) {
    console.error("Error al obtener grado por ID:", error);
    return null;
  }
};

const getGradosByPeriodoLectivo =async (periodoLectivoId) => {
  let results = null;
  try{
    const response = await api.post(`/academico/grados/get_grados_by_periodo/`, {
      periodo_lectivo_id: periodoLectivoId
    });
    if(response.status !== 200){
      throw new Error("Fallo al obtener los grados por periodo lectivo");
    }
    results = response.data.grados;
    console.log(results);
  }catch(error){
    console.error("Error al obtener grados por periodo lectivo:", error);
  }
  return results
}

const gradoService = {
  createGrado,
  updateGrado,
  deleteGrado,
  getGrados,
  getGradoById,
  getGradosByPeriodoLectivo
};

export default gradoService;
