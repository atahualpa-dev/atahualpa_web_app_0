import api from '../axios.js';

// Servicio para operaciones CRUD y paginación de actividades complementarias
const getActividades = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    let url = `/horarios/actividades_complementarias/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }
    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener actividades complementarias');
    const actividades = Array.isArray(response.data.results)
      ? response.data.results.filter((e) => e)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));
    return {
      actividades,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error('Error al obtener actividades complementarias:', error);
    return {
      actividades: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

export default {
  list: () => api.get('/horarios/actividades_complementarias/'),
  retrieve: (id) => api.get(`/horarios/actividades_complementarias/${id}/`),
  create: (data) => api.post('/horarios/actividades_complementarias/', data).then(r => ({ success: true, ...r.data })).catch(e => ({ success: false, message: e?.response?.data?.error || e.message })),
  update: (id, data) => api.put(`/horarios/actividades_complementarias/${id}/`, data).then(r => ({ success: true, ...r.data })).catch(e => ({ success: false, message: e?.response?.data?.error || e.message })),
  delete: (id) => api.delete(`/horarios/actividades_complementarias/${id}/`).then(() => ({ success: true })).catch(e => ({ success: false, message: e?.response?.data?.error || e.message })),
  getActividades,
};
