import api from '../axios';

export default {
  async retrieve(id) {
    return api.get(`/horarios/bloques-horarios/${id}/`);
  }
};
