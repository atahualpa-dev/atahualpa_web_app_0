import api from '../axios.js';

export default {
  list: () => api.get('/api/academico/relaciones_laborales/'),
  retrieve: (id) => api.get(`/api/academico/relaciones_laborales/${id}/`),
  create: (data) => api.post('/api/academico/relaciones_laborales/', data),
  update: (id, data) => api.put(`/api/academico/relaciones_laborales/${id}/`, data),
  delete: (id) => api.delete(`/api/academico/relaciones_laborales/${id}/`),
};