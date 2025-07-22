import api from '../axios.js';

const getRepresentantes = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    let url = `/academico/representantes/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener representantes');

    const representantes = Array.isArray(response.data.results)
      ? response.data.results.filter((r) => r)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      representantes,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error('Error al obtener representantes:', error);
    return {
      representantes: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

export default {
  list: () => api.get('/academico/representantes/'),
  retrieve: (id) => api.get(`/academico/representantes/${id}/`),
  create: (data) => api.post('/academico/representantes/', data),
  update: (id, data) => api.put(`/academico/representantes/${id}/`, data),
  delete: (id) => api.delete(`/academico/representantes/${id}/`),
  getRepresentantes,
};
