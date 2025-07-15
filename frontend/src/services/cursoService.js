import api from "../axios.js";

const createCurso = async (cursoData) => {
  let result = false;
  try {
    const response = await api.post("/academico/cursos/", cursoData);
    if (response.status !== 201) {
      throw new Error("Fallo al crear el curso");
    }
    result = true;
  } catch (error) {
    console.error("Error al crear curso:", error);
  }
  return result;
};

const updateCurso = async (id, cursoData) => {
  let result = false;
  try {
    const response = await api.put(`/academico/cursos/${id}/`, cursoData);
    if (response.status !== 200) {
      throw new Error("Fallo al actualizar el curso");
    }
    result = true;
  } catch (error) {
    console.error("Error al actualizar curso:", error);
  }
  return result;
};

const deleteCurso = async (id) => {
  let result = false;
  try {
    const response = await api.delete(`/academico/cursos/${id}/`);
    if (response.status !== 204) {
      throw new Error("Fallo al eliminar el curso");
    }
    result = true;
  } catch (error) {
    console.error("Error al eliminar curso:", error);
  }
  return result;
};

const existsCurso = async (nombre, id = null) => {
  let result = false;
  try {
    const response = await api.post("/academico/cursos/exists/", {
      nombre: nombre,
      curso_id: id,
    });
    if (response.status !== 200) {
      throw new Error("Fallo al verificar existencia del curso");
    } else {
      result = response.data.exists;
    }
  } catch (error) {
    console.error("Error al verificar existencia de curso:", error);
  }
  return result;
};

const getCursos = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  let results = null;
  try {
    let url = `/academico/cursos/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if(extraFilters){
      Object.keys(extraFilters).forEach((key) => {
        url += `&${key}=${encodeURIComponent(extraFilters[key])}`;
      });
    }
    const response = await api.get(url);
    if (response.status !== 200) {
      throw new Error("Fallo al obtener cursos");
    }
    const cursos = Array.isArray(response.data.results)
      ? response.data.results.filter((c) => c)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));
    results = {
      cursos,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error("Error al obtener cursos:", error);
  }
  return results || { cursos: [], count: 0, totalPages: 1, success: false };
};

const cursoService = {
  createCurso,
  updateCurso,
  deleteCurso,
  existsCurso,
  getCursos,
};

export default cursoService;
