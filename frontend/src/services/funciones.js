import api from '../axios.js';

export default {
  list: () => api.get('/api_academico/funciones/'),
  retrieve: (id) => api.get(`/api_academico/funciones/${id}/`),
  create: (data) => api.post('/api_academico/funciones/', data),
  update: (id, data) => api.put(`/api_academico/funciones/${id}/`, data),
  delete: (id) => api.delete(`/api_academico/funciones/${id}/`),
};