import api from '../axios.js';

// Servicio para operaciones CRUD y paginación de estudiantes
const getEstudiantes = async (page = 1, search = null, extraFilters = {}) => {
  const pageSize = 20;
  try {
    // Construye la URL con paginación, búsqueda y filtros extra
    let url = `/academico/estudiantes/?page=${page}`;
    if (search) {
      url += `&search=${encodeURIComponent(search)}`;
    }
    if (extraFilters) {
      Object.entries(extraFilters).forEach(([key, value]) => {
        url += `&${key}=${encodeURIComponent(value)}`;
      });
    }

    // Llama a la API para obtener los estudiantes
    const response = await api.get(url);
    if (response.status !== 200) throw new Error('Fallo al obtener estudiantes');

    // Procesa la respuesta y calcula la paginación
    const estudiantes = Array.isArray(response.data.results)
      ? response.data.results.filter((e) => e)
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));

    return {
      estudiantes,
      count,
      totalPages,
      success: true,
    };
  } catch (error) {
    // Manejo de error: log y respuesta amigable
    console.error('Error al obtener estudiantes:', error);
    return {
      estudiantes: [],
      count: 0,
      totalPages: 1,
      success: false,
    };
  }
};

// Exporta los métodos CRUD y paginados del servicio de estudiantes
export default {
  list: () => api.get('/academico/estudiantes/'), // Listar todas (sin paginación)
  retrieve: (id) => api.get(`/academico/estudiantes/${id}/`), // Obtener una por ID
  create: (data) => api.post('/academico/estudiantes/', data), // Crear nuevo estudiante
  update: (id, data) => api.put(`/academico/estudiantes/${id}/`, data), // Editar estudiante
  delete: (id) => api.delete(`/academico/estudiantes/${id}/`), // Eliminar estudiante
  getEstudiantes, // Listar paginado y con búsqueda
};