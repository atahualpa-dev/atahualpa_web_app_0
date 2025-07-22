import api from '../axios.js';

const getFunciones = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    let url = `/academico/funciones/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener funciones');

    const funciones = Array.isArray(response.data.results)
      ? response.data.results.filter((f) => f)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      funciones,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error('Error al obtener funciones:', error);
    return {
      funciones: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

export default {
  list: () => api.get('/academico/funciones/'),
  retrieve: (id) => api.get(`/academico/funciones/${id}/`),
  create: (data) => api.post('/academico/funciones/', data),
  update: (id, data) => api.put(`/academico/funciones/${id}/`, data),
  delete: (id) => api.delete(`/academico/funciones/${id}/`),
  getFunciones,
};
