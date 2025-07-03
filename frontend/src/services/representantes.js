import api from '../axios.js';

export default {
  list: () => api.get('/api_academico/representantes/'),
  retrieve: (id) => api.get(`/api_academico/representantes/${id}/`),
  create: (data) => api.post('/api_academico/representantes/', data),
  update: (id, data) => api.put(`/api_academico/representantes/${id}/`, data),
  delete: (id) => api.delete(`/api_academico/representantes/${id}/`),
};