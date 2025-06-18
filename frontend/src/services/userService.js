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

const userService = {
  createUser,
};

export default userService;
