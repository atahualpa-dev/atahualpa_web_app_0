import api from '../axios.js';

export default {
  list: () => api.get('/academico/funciones/'),
  retrieve: (id) => api.get(`/academico/funciones/${id}/`),
  create: (data) => api.post('/academico/funciones/', data),
  update: (id, data) => api.put(`/academico/funciones/${id}/`, data),
  delete: (id) => api.delete(`/academico/funciones/${id}/`),
};