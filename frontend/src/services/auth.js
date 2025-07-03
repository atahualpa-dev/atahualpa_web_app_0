import api from "../axios.js";

const logout = async () =>{
    const refresh = localStorage.getItem('refresh_token');
    try{
        const response = await api.post('/api/usuarios/auth/logout/', { refresh });
        if (response.status !== 205){
            throw new Error('Logout fallido');
        }
    }catch(error){
        console.log('Error al cerrar sesión: ', error);
    }
}

const authService = {
    logout
}

export default authService;