import api from '../axios';

export default {
  async create(data) {
    return api.post('academico/asistencias/', data);
  },
  async update(id, data) {
    return api.put(`academico/asistencias/${id}/`, data);
  },
  async list(params) {
    return api.get('academico/asistencias/', { params });
  },
  async retrieve(id) {
    return api.get(`academico/asistencias/${id}/`);
  }
};
