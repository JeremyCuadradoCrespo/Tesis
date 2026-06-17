// ─── Interfaces para Usuarios ────────────────────────────────────────────────

export interface Usuario {
  id_usuario: number;
  id_rol: number;
  nombre: string;
  apelido: string;
  correo: string;
  fecha_creacion?: string | null;
  // Propiedades adicionales de respuesta
  rol_nombre?: string;
}

export interface UsuarioCreate {
  nombre: string;
  apelido: string;
  correo: string;
  id_rol: number;
  contrasena: string;
}

export interface UsuarioUpdate {
  nombre?: string;
  apelido?: string;
  correo?: string;
  id_rol?: number;
  contrasena?: string;
}

export const USUARIO_ESTADOS = ["activo", "inactivo"] as const;
