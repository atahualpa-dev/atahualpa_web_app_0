import api from '../axios.js';

export default {
  list: () => api.get('/academico/docentes/'),
  retrieve: (id) => api.get(`/academico/docentes/${id}/`),
  create: (data) => api.post('/academico/docentes/', data),
  update: (id, data) => api.put(`/academico/docentes/${id}/`, data),
  delete: (id) => api.delete(`/academico/docentes/${id}/`),
};