import api from '../axios.js';

// Servicio para operaciones CRUD y paginación de docentes
const getDocentes = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    // Construye la URL con paginación, búsqueda y filtros extra
    let url = `/academico/docentes/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    // Llama a la API para obtener los docentes
    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener docentes');

    // Procesa la respuesta y calcula la paginación
    const docentes = Array.isArray(response.data.results)
      ? response.data.results.filter((e) => e)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      docentes,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    // Manejo de error: log y respuesta amigable
    console.error('Error al obtener docentes:', error);
    return {
      docentes: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

const getDocentesByIds = async (list) =>{
  let results = null;
  if (!list) return [];
  try{
    const response = await api.post('/academico/docentes/get_docentes_by_ids/', {docente_ids: list});
    if(response.status !== 200) throw new Error("Fallo al obtener docentes");
    results = response.data;
  }catch(error){
    console.error("Error al obtener docentes:", error);
  }
  return results || []
}

export default {
  list: () => api.get('/academico/docentes/'),
  retrieve: (id) => api.get(`/academico/docentes/${id}/`),
  create: (data) => api.post('/academico/docentes/', data),
  update: (id, data) => api.put(`/academico/docentes/${id}/`, data),
  delete: (id) => api.delete(`/academico/docentes/${id}/`),
  getDocentes,
  getDocentesByIds
};