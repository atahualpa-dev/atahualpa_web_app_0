import axios from "axios";
import router  from "./router/index.js";

const api = axios.create({
    baseURL: "http://localhost:8000/api/", // ajusta según tu backend
});

// Interceptor para manejar expiración del access token
api.interceptors.response.use(
    (response) => response,
    async (error) => {
        const originalRequest = error.config;
        // Si el error es 401 y no es una petición de refresh, intenta renovarlo
        if (error.response?.status === 401 && !originalRequest._retry) {
            originalRequest._retry = true;
            try {
                const refreshToken = localStorage.getItem("refresh_token");
                const refreshResponse = await axios.post("/usuarios/auth/token/refresh/", {
                    refresh: refreshToken,
                });
                const newAccess = refreshResponse.data.access;
                localStorage.setItem("access_token", newAccess);
                axios.defaults.headers.common["Authorization"] = `Bearer ${newAccess}`;
                originalRequest.headers["Authorization"] = `Bearer ${newAccess}`;
                return api(originalRequest); // Reintenta la petición original
            } catch (refreshError) {
                // Token inválido, redirige al login
                localStorage.removeItem("access_token");
                localStorage.removeItem("refresh_token");
                if (router.currentRoute.value.name !== 'login') {
                    router.push({ name: "login" });
                }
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
