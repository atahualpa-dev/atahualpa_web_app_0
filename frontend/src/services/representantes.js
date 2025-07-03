import api from '../axios.js';

export default {
  list: () => api.get('/academico/representantes/'),
  retrieve: (id) => api.get(`/academico/representantes/${id}/`),
  create: (data) => api.post('/academico/representantes/', data),
  update: (id, data) => api.put(`/academico/representantes/${id}/`, data),
  delete: (id) => api.delete(`/academico/representantes/${id}/`),
};