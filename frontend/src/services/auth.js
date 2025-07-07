import api from "../axios.js";

const logout = async () =>{
    const refresh = localStorage.getItem('refresh_token');
    try{
        const response = await api.post('/usuarios/auth/logout/', { refresh });
        if (response.status !== 205){
            throw new Error('Logout fallido');
        }
    }catch(error){
        console.log('Error al cerrar sesión: ', error);
    }
}

const confirmPassword = async (password) => {
  let result = false;
  try{
    const response = await api.post('usuarios/auth/password-confirmation/', { password });
    if (response.status !== 200) {
      throw new Error("Fallo al verificar la contraseña del usuario");
    }
    result = response.data.success;
  } catch(error){
    console.error("Error al verificar la contraseña del usuario:", error)
  }
  return result;
};

const authService = {
    logout,
    confirmPassword
}

export default authService;