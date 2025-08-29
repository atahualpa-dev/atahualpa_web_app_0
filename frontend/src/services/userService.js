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

const existsUsername = async (username, user_id=null, exclude_inactive=false ) => {
  let result = false;
  try {
    const response = await api.post("usuarios/exists_username/", { username, user_id, exclude_inactive });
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

const existsUserEmail = async (email, user_id=null, exclude_inactive=false) =>{
  let result = false;
  try{
    const response = await api.post("usuarios/exists_email/", { email, user_id, exclude_inactive }); 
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

const list = () => api.get('/usuarios/');

const getUsersCustom = async(page = 1, search=null, extraFilters={}) =>{
  const pageSize = 20;
  let results = null;
  try{
    let url = `/usuarios/?page=${page}`;
    if(search){
      url += `&search=${encodeURIComponent(search)}`;
    }
    if(extraFilters){
      Object.keys(extraFilters).forEach((key) => {
        url += `&${key}=${encodeURIComponent(extraFilters[key])}`;
      });
    }
    const response = await api.get(url);
    if (response.status !== 200) {
      throw new Error("Fallo al obtener los usuarios");
    }
    const users = Array.isArray(response.data.results) 
      ? response.data.results 
      : [];
    const count = response.data.count || 0;
    const totalPages = Math.max(1, Math.ceil(count / pageSize));
    results = { users, count, totalPages, success: true };
  }catch(error){
    console.error("Error al obtener los usuarios", error);
  }
  return results || {users: [], count: 0, totalPages: 1, success: false};
}

const me = async () => {
  let result = null;
  try {
    const response = await api.get("/usuarios/user-profile/me/");
    if (response.status === 200) {
      result = response.data;
    } else {
      throw new Error("Fallo al obtener el usuario");
    }
  } catch (error) {
    console.error("Error al obtener el usuario:", error);
  }
  return result;
}

const updateUserProfile = async (id, userData) => {
  let results = null
  try {
    const response = await api.put(`/usuarios/user-profile/${id}/`, userData);
    if (response.status !== 200) {
      throw new Error("Failed to update user profile");
    }
    results = {
      success: true,
      data: response.data
    }
  } catch (error) {
    console.error("Error updating user profile:", error);
  }
  return results || {success: false, data: {}};
};

const getGroups = async () => {
  let results = null;
  try {
    const response = await api.get('/usuarios/groups');
    if (response.status !== 200) {
      throw new Error("Fallo al obtener los grupos");
    }
    results = response.data;
  } catch (error) {
    console.error("Error al obtener los grupos:", error);
  }
  return results || [];
}

const userService = {
  createUser,
  existsUsername,
  updateUser,
  existsUserEmail,
  list,
  getUsersCustom,
  me,
  updateUserProfile,
  getGroups
};

export default userService;
