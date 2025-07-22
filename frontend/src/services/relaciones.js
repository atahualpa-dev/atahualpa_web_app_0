import api from '../axios.js';

const getRelaciones = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    let url = `/academico/relaciones_laborales/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener relaciones');

    const relaciones = Array.isArray(response.data.results)
      ? response.data.results.filter((r) => r)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      relaciones,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error('Error al obtener relaciones:', error);
    return {
      relaciones: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

export default {
  list: () => api.get('/academico/relaciones_laborales/'),
  retrieve: (id) => api.get(`/academico/relaciones_laborales/${id}/`),
  create: (data) => api.post('/academico/relaciones_laborales/', data),
  update: (id, data) => api.put(`/academico/relaciones_laborales/${id}/`, data),
  delete: (id) => api.delete(`/academico/relaciones_laborales/${id}/`),
  getRelaciones,
};
