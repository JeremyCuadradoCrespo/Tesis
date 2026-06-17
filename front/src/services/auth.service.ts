import { AUTH_LOGIN } from "../constants/authRoutesConstants";
import { TOKEN_KEY, USER_KEY } from "../constants/authStorageConstants";
import type { LoginRequest, LoginResponse } from "../models/auth.model";
import api from "./api";

// ─── Funciones de servicio ────────────────────────────────────────────────────
export const login = async (data: LoginRequest): Promise<LoginResponse> => {
  const response = await api.post<LoginResponse>(AUTH_LOGIN, data);
  return response.data;
};

export const logout = (): void => {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(USER_KEY);
};
