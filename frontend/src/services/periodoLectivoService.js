import api from "../axios.js";
const createPeriodoLectivo = async (periodoLectivoData) => {
  let result = false;
  try {
    const response = await api.post(
      "/academico/periodos_lectivos/",
      periodoLectivoData
    );
    if (response.status !== 201) {
      throw new Error("Failed to create periodo lectivo");
    }
    result = true;
  } catch (error) {
    console.error("Error creating periodo lectivo:", error);
  }
  return result;
};

const updatePeriodoLectivo = async (id, periodoLectivoData) => {
  let result = false;
  try {
    const response = await api.put(
      `/academico/periodos_lectivos/${id}/`,
      periodoLectivoData
    );
    if (response.status !== 200) {
      throw new Error("Failed to update periodo lectivo");
    }
    result = true;
  } catch (error) {
    console.error("Error updating periodo lectivo:", error);
  }
  return result;
};

const deletePeriodoLectivo = async (id) => {
  let result = false;
  try {
    const response = await api.delete(`/academico/periodos_lectivos/${id}/`);
    if (response.status !== 204) {
      throw new Error("Failed to delete periodo lectivo");
    }
    result = true;
  } catch (error) {
    console.error("Error deleting periodo lectivo:", error);
  }
  return result;
};

const existsPeriodoLectivo = async (name, id = null) => {
  let result = false;
  try {
    const response = await api.post("academico/periodos_lectivos/exists/", {
      nombre: name,
      periodo_lectivo_id: id,
    });
    if (response.status !== 200) {
      throw new Error("Fallo al verificar la existencia del periodo lectivo");
    } else {
      result = response.data.exists;
    }
  } catch (error) {
    console.error(
      "Error al verificar la existencia del periodo lectivo:",
      error
    );
  }
  return result;
};

const getPeriodosLectivos = async (page = 1, search = null, extraFilters = {}, pageSize = 20) => {
  let results = null;
  try {
    let url = `/academico/periodos_lectivos/?page=${page}`;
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
      throw new Error("Fallo al obtener periodos lectivos");
    }

    const periodosLectivos = Array.isArray(response.data.results)
      ? response.data.results.filter((p) => p)
      : [];

    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    results = {
      periodosLectivos,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error("Error al obtener periodos lectivos:", error);
  }

  return results || { periodosLectivos: [], count: 0, totalPages: 1, success: false };
};

const finishPeriodolectivo = async (id) =>{
  let result = false;
  try{
    const response = await api.post(`/academico/periodos_lectivos/${id}/end_periodo/`);
    if (response.status !== 200) {
      throw new Error("Fallo al finalizar periodos lectivos");
    }
    result = true;
    console.log(result)
  }catch(error){
    console.error("Error al finalizar periodos lectivos:", error);
  }
  return result;
}

const getCurrentPeriodoLectivo = async () => {
  let result = null;
  try {
    const response = await api.get("/academico/periodos_lectivos/get_current_periodo/");
    if (response.status !== 200) {
      throw new Error("Fallo al obtener el periodo lectivo actual");
    }
    result = response.data.periodo_lectivo;
  } catch (error) {
    console.error("Error al obtener el periodo lectivo actual:", error);
  }
  return result;
}

const periodoLectivoService = {
  createPeriodoLectivo,
  updatePeriodoLectivo,
  existsPeriodoLectivo,
  getPeriodosLectivos,
  deletePeriodoLectivo,
  finishPeriodolectivo,
  getCurrentPeriodoLectivo,
};

export default periodoLectivoService;
