import api from "../axios.js";

const createUser = async (userData) => {
  let result = false;
  try {
    const response = await api.post("/usuarios/", userData);
    if (response.status !== 201) {
      throw new Error("Failed to create user");
    }
    result = true;
  } catch (error) {
    console.error("Error creating user:", error);
  }
  return result;
};

const existsUsername = async (username, user_id=null) => {
  let result = false;
  try {
    const response = await api.post("usuarios/exists_username/", { username, user_id });
    if (response.status === 200) {
      result = response.data.exists;
    } else {
      throw new Error("Fallo al verificar la existencia del usuario");
    }
  } catch (error) {
    console.error("Fallo al verificar la existencia del usuario:", error);
  }
  return result;
};

const existsUserEmail = async (email, user_id=null) =>{
  let result = false;
  try{
    const response = await api.post("usuarios/exists_email/", { email, user_id }); 
    if (response.status === 200) {
      result = response.data.exists;
    } else {
      throw new Error("Fallo al verificar la existencia del usuario");
    }
  }catch(error){
    console.error("Error al verificar la existencia del usuario:", error)
  }
  return result;
}

const updateUser = async (id, userData) => {
  let result = false;
  try {
    const response = await api.patch(`/usuarios/${id}/`, userData);
    if (response.status !== 200) {
      throw new Error("Failed to update user");
    }
    result = true;
  } catch (error) {
    console.error("Error updating user:", error);
  }
  return result;
};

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

const userService = {
  createUser,
  existsUsername,
  updateUser,
  existsUserEmail,
  confirmPassword
};

export default userService;
