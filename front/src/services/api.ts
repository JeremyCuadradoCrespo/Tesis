import axios from "axios";
import { APP_LOGIN } from "../constants/authRoutesConstants";
import {
  API_BASE_URL,
  API_CONTENT_TYPE,
  API_TIMEOUT,
} from "../constants/authServiceConstants";
import { TOKEN_KEY, USER_KEY } from "../constants/authStorageConstants";

// ─── Instancia centralizada de Axios ──────────────────────────────────────────
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: API_TIMEOUT,
  headers: { "Content-Type": API_CONTENT_TYPE },
});

// ─── Interceptor de request (adjunta token si existe) ──────────────────────────
api.interceptors.request.use((config) => {
  const token = localStorage.getItem(TOKEN_KEY);
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// ─── Interceptor de response (maneja errores globales) ────────────────────────
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem(TOKEN_KEY);
      localStorage.removeItem(USER_KEY);
      window.location.href = APP_LOGIN;
    }
    return Promise.reject(error);
  },
);

export default api;
