import api from '../axios.js';

export default {
  list: () => api.get('/api/academico/docentes/'),
  retrieve: (id) => api.get(`/api/academico/docentes/${id}/`),
  create: (data) => api.post('/api/academico/docentes/', data),
  update: (id, data) => api.put(`/api/academico/docentes/${id}/`, data),
  delete: (id) => api.delete(`/api/academico/docentes/${id}/`),
};