import api from '../axios.js';

// Servicio para operaciones CRUD y paginación de representantes
const getRepresentantes = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    // Construye la URL con paginación, búsqueda y filtros extra
    let url = `/academico/representantes/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    // Llama a la API para obtener los representantes
    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener representantes');

    // Procesa la respuesta y calcula la paginación
    const representantes = Array.isArray(response.data.results)
      ? response.data.results.filter((r) => r)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      representantes,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    // Manejo de error: log y respuesta amigable
    console.error('Error al obtener representantes:', error);
    return {
      representantes: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

// Exporta los métodos CRUD y paginados del servicio de representantes
export default {
  list: () => api.get('/academico/representantes/'), // Listar todas (sin paginación)
  retrieve: (id) => api.get(`/academico/representantes/${id}/`), // Obtener una por ID
  create: (data) => api.post('/academico/representantes/', data), // Crear nuevo representante
  update: (id, data) => api.put(`/academico/representantes/${id}/`, data), // Editar representante
  delete: (id) => api.delete(`/academico/representantes/${id}/`), // Eliminar representante
  getRepresentantes, // Listar paginado y con búsqueda
};
