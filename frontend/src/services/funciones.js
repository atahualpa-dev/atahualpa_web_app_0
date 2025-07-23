import api from '../axios.js';

// Servicio para operaciones CRUD y paginación de funciones
const getFunciones = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    // Construye la URL con paginación, búsqueda y filtros extra
    let url = `/academico/funciones/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    // Llama a la API para obtener las funciones
    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener funciones');

    // Procesa la respuesta y calcula la paginación
    const funciones = Array.isArray(response.data.results)
      ? response.data.results.filter((f) => f)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      funciones,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    // Manejo de error: log y respuesta amigable
    console.error('Error al obtener funciones:', error);
    return {
      funciones: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

// Exporta los métodos CRUD y paginados del servicio de funciones
export default {
  list: () => api.get('/academico/funciones/'), // Listar todas (sin paginación)
  retrieve: (id) => api.get(`/academico/funciones/${id}/`), // Obtener una por ID
  create: (data) => api.post('/academico/funciones/', data), // Crear nueva función
  update: (id, data) => api.put(`/academico/funciones/${id}/`, data), // Editar función
  delete: (id) => api.delete(`/academico/funciones/${id}/`), // Eliminar función
  getFunciones, // Listar paginado y con búsqueda
};
