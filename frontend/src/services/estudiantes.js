import api from '../axios.js';

const getEstudiantes = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    let url = `/academico/estudiantes/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener estudiantes');

    const estudiantes = Array.isArray(response.data.results)
      ? response.data.results.filter((e) => e)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      estudiantes,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    console.error('Error al obtener estudiantes:', error);
    return {
      estudiantes: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

export default {
  list: () => api.get('/academico/estudiantes/'),
  retrieve: (id) => api.get(`/academico/estudiantes/${id}/`),
  create: (data) => api.post('/academico/estudiantes/', data),
  update: (id, data) => api.put(`/academico/estudiantes/${id}/`, data),
  delete: (id) => api.delete(`/academico/estudiantes/${id}/`),
  getEstudiantes,
};