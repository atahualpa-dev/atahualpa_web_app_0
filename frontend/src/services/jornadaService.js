import api from "../axios.js";

const createJornada = async (jornadaData) => {
  try {
    const response = await api.post("/academico/jornadas/", jornadaData);
    if (response.status !== 201) {
      throw new Error("Fallo al crear la jornada");
    }
    return { success: true, jornada: response.data };
  } catch (error) {
    console.error("Error al crear jornada:", error);
    return { success: false, message: error?.message || 'Error al crear jornada.', jornada: null };
  }
};

const updateJornada = async (id, jornadaData) => {
  try {
    const response = await api.put(`/academico/jornadas/${id}/`, jornadaData);
    if (response.status !== 200) {
      throw new Error("Fallo al actualizar la jornada");
    }
    return { success: true, jornada: response.data };
  } catch (error) {
    console.error("Error al actualizar jornada:", error);
    return { success: false, message: error?.message || 'Error al actualizar jornada.' , jornada: null };
  }
};

const deleteJornada = async (id) => {
  try {
    const response = await api.delete(`/academico/jornadas/${id}/`);
    if (response.status !== 204) {
      throw new Error("Fallo al eliminar la jornada");
    }
    return { success: true };
  } catch (error) {
    console.error("Error al eliminar jornada:", error);
    return { success: false, message: error?.message || 'Error al eliminar jornada.' };
  }
};

const setBloquesHorariosJornadas  = async (jornadaId , bloques) =>{
  let result = false;
  try{
    const response = await api.post("/academico/jornadas/guardar-bloques-horarios/", {
      jornada: jornadaId,
      bloques_horarios: bloques
    })
    if(response.status !== 200){
      throw new Error("Fallo al guardar los bloques de horarios de la jornada");
    }
    result = true;
  }catch(error){
    console.error("Error al eliminar bloques horarios:", error);
  }
  return result;
}

const existsJornada = async (nombre, id = null) => {
  let result = false;
  try {
    const response = await api.post("/academico/jornadas/exists/", {
      nombre: nombre,
      jornada_id: id,
    });
    if (response.status !== 200) {
      throw new Error("Fallo al verificar existencia de la jornada");
    } else {
      result = response.data.exists;
    }
  } catch (error) {
    console.error("Error al verificar existencia de jornada:", error);
  }
  return result;
};

const getJornadas = async (page = 1, search = null, extraFilters = {}, pageSize = 20) => {
  let results = null;
  try {
    let url = `/academico/jornadas/?page=${page}`;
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
      throw new Error("Fallo al obtener jornadas");
    }

    const jornadas = Array.isArray(response.data.results)
      ? response.data.results.filter((j) => j)
      : [];

    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    results = {
      jornadas,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error("Error al obtener jornadas:", error);
  }

  return results || { jornadas: [], count: 0, totalPages: 1, success: false };
};

const jornadaService = {
  createJornada,
  updateJornada,
  deleteJornada,
  existsJornada,
  getJornadas,
  setBloquesHorariosJornadas
};

export default jornadaService;
