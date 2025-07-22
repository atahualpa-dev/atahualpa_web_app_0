import api from '../axios.js';

// Servicio para operaciones CRUD y paginación de relaciones laborales
const getRelaciones = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    // Construye la URL con paginación, búsqueda y filtros extra
    let url = `/academico/relaciones_laborales/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    // Llama a la API para obtener las relaciones laborales
    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener relaciones');

    // Procesa la respuesta y calcula la paginación
    const relaciones = Array.isArray(response.data.results)
      ? response.data.results.filter((r) => r)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      relaciones,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    // Manejo de error: log y respuesta amigable
    console.error('Error al obtener relaciones:', error);
    return {
      relaciones: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

// Exporta los métodos CRUD y paginados del servicio de relaciones laborales
export default {
  list: () => api.get('/academico/relaciones_laborales/'), // Listar todas (sin paginación)
  retrieve: (id) => api.get(`/academico/relaciones_laborales/${id}/`), // Obtener una por ID
  create: (data) => api.post('/academico/relaciones_laborales/', data), // Crear nueva relación
  update: (id, data) => api.put(`/academico/relaciones_laborales/${id}/`, data), // Editar relación
  delete: (id) => api.delete(`/academico/relaciones_laborales/${id}/`), // Eliminar relación
  getRelaciones, // Listar paginado y con búsqueda
};
