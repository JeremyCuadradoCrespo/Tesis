// ─── Interfaces para Roles ────────────────────────────────────────────────────

export interface Rol {
  id_rol: number;
  nombre_rol: string;
  descripcion?: string | null;
}

export interface RolCreate {
  nombre_rol: string;
  descripcion?: string | null;
}

export interface RolUpdate {
  nombre_rol?: string;
  descripcion?: string | null;
}
