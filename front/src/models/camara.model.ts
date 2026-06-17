// ─── Interfaces para Cámaras ──────────────────────────────────────────────────

export interface Camara {
  id_camara: number;
  id_zona: number;
  codigo_camara: string;
  ip_direccion?: string | null;
  estado_conexion?: string | null;
  ultima_conexion?: string | null;
  // Propiedades adicionales de respuesta
  zona_nombre?: string;
}

export interface CamaraCreate {
  id_zona: number;
  codigo_camara: string;
  ip_direccion?: string | null;
  estado_conexion?: string | null;
}

export interface CamaraUpdate {
  id_zona?: number;
  codigo_camara?: string;
  ip_direccion?: string | null;
  estado_conexion?: string | null;
}

export const CAMARA_ESTADOS = ["activo", "inactivo", "mantenimiento"] as const;
