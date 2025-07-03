import api from '../axios.js';

export default {
  list: () => api.get('/academico/relaciones_laborales/'),
  retrieve: (id) => api.get(`/academico/relaciones_laborales/${id}/`),
  create: (data) => api.post('/academico/relaciones_laborales/', data),
  update: (id, data) => api.put(`/academico/relaciones_laborales/${id}/`, data),
  delete: (id) => api.delete(`/academico/relaciones_laborales/${id}/`),
};