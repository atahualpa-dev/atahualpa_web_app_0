import api from '../axios.js';

// Servicio para operaciones CRUD y paginación de especialidades
const getEspecialidades = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    // Construye la URL con paginación, búsqueda y filtros extra
    let url = `/academico/especialidades/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    // Llama a la API para obtener las especialidades
    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener especialidades');

    // Procesa la respuesta y calcula la paginación
    const especialidades = Array.isArray(response.data.results)
      ? response.data.results.filter((e) => e)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      especialidades,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    // Manejo de error: log y respuesta amigable
    console.error('Error al obtener especialidades:', error);
    return {
      especialidades: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

export default {
  list: () => api.get('/academico/especialidades/'),
  retrieve: (id) => api.get(`/academico/especialidades/${id}/`),
  create: (data) => api.post('/academico/especialidades/', data).then(r => ({ success: true, ...r.data })).catch(e => ({ success: false, message: e?.response?.data?.error || e.message })),
  update: (id, data) => api.put(`/academico/especialidades/${id}/`, data).then(r => ({ success: true, ...r.data })).catch(e => ({ success: false, message: e?.response?.data?.error || e.message })),
  delete: (id) => api.delete(`/academico/especialidades/${id}/`).then(() => ({ success: true })).catch(e => ({ success: false, message: e?.response?.data?.error || e.message })),
  getEspecialidades,
};
