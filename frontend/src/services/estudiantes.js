import api from '../axios.js';

export default {
  list: () => api.get('/api_academico/estudiantes/'),
  retrieve: (id) => api.get(`/api_academico/estudiantes/${id}/`),
  create: (data) => api.post('/api_academico/estudiantes/', data),
  update: (id, data) => api.put(`/api_academico/estudiantes/${id}/`, data),
  delete: (id) => api.delete(`/api_academico/estudiantes/${id}/`),
};