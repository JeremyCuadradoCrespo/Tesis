// ─── Interfaces para Zonas ────────────────────────────────────────────────────

export interface Zona {
  id_zona: number;
  nombre_zona: string;
  nivel_riesgo?: string | null;
  capacidad_max?: number | null;
  tiempo_toleracia_segundo?: number | null;
}

export interface ZonaCreate {
  nombre_zona: string;
  nivel_riesgo?: string | null;
  capacidad_max?: number | null;
  tiempo_toleracia_segundo?: number | null;
}

export interface ZonaUpdate {
  nombre_zona?: string;
  nivel_riesgo?: string | null;
  capacidad_max?: number | null;
  tiempo_toleracia_segundo?: number | null;
}

export const ZONA_NIVELES_RIESGO = ["bajo", "medio", "alto"] as const;
