import api from '../axios.js';

const getDocentes = async (page = 1, search = null, extraFilters = null, pageSize = 20) => {
  let results = null;
  try {
    let url = `/academico/docentes/?page=${page}`;
    if (search) url += `&search=${encodeURIComponent(search)}`;
    if (extraFilters) {
      for (const key in extraFilters) {
        if (extraFilters[key]) {
          url += `&${key}=${encodeURIComponent(extraFilters[key])}`;
        }
      }
    }
    const response = await api.get(url);
    if (response.status !== 200) {
      throw new Error("Fallo al obtener docentes");
    }
    const docentes = Array.isArray(response.data.results) ? response.data.results : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));
    results = {
      docentes,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error("Error al obtener docentes:", error);
  }
  console.log("Resultados obtenidos:", results);
  return results || { docentes: [], count: 0, totalPages: 1, success: false };
};

export default {
  list: () => api.get('/academico/docentes/'),
  retrieve: (id) => api.get(`/academico/docentes/${id}/`),
  create: (data) => api.post('/academico/docentes/', data),
  update: (id, data) => api.put(`/academico/docentes/${id}/`, data),
  delete: (id) => api.delete(`/academico/docentes/${id}/`),
  getDocentes,
};