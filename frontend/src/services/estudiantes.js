import api from '../axios.js';

export default {
  list: () => api.get('/academico/estudiantes/'),
  retrieve: (id) => api.get(`/academico/estudiantes/${id}/`),
  create: (data) => api.post('/academico/estudiantes/', data),
  update: (id, data) => api.put(`/academico/estudiantes/${id}/`, data),
  delete: (id) => api.delete(`/academico/estudiantes/${id}/`),
};