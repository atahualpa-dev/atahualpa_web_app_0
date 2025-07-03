import axios from "axios";
import router  from "./router/index.js";

const api = axios.create({
    baseURL: "http://localhost:8000/api/", 
});

api.interceptors.response.use(
    response => response,
    async error => {
        const originalRequest = error.config;

        if (error.response?.status === 401 && !originalRequest._retry && 
            !originalRequest.url.includes('auth/refresh')) {
            
            originalRequest._retry = true;
            const refreshToken = localStorage.getItem('refresh_token');

            if (!refreshToken) {
                router.push({ name: 'login' });
                return Promise.reject(error);
            }

            try {
                delete api.defaults.headers.common['Authorization'];
                
                const refreshResponse = await api.post('usuarios/auth/refresh/', {
                    refresh: refreshToken
                });
                
                const newAccess = refreshResponse.data.access;
                localStorage.setItem('access_token', newAccess);
                
                api.defaults.headers.common['Authorization'] = `Bearer ${newAccess}`;
                originalRequest.headers['Authorization'] = `Bearer ${newAccess}`;
                
                return api(originalRequest);
            } catch (refreshError) {
                localStorage.removeItem('access_token');
                localStorage.removeItem('refresh_token');
                router.push({ name: 'login' });
                return Promise.reject(refreshError);
            }
        }
        return Promise.reject(error);
    }
);


// Añadir token automáticamente si existe
api.interceptors.request.use((config) => {
    const token = localStorage.getItem("access_token");
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

export default api;
