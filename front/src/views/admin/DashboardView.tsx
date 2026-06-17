import { Activity, AlertTriangle, Camera, ShieldCheck } from "lucide-react";

export const DashboardView = () => {
  return (
    <div>
      {/* Header */}
      <div className="mb-6">
        <div
          style={{
            fontSize: 24,
            fontWeight: 700,
            color: "#000",
            letterSpacing: "-0.01em",
          }}
        >
          Dashboard
        </div>
        <div className="mt-1" style={{ fontSize: 13, color: "#6b6b6b" }}>
          Resumen general del sistema de monitoreo EPP
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
        <div className="bg-white border border-[#e5e5e5] rounded-lg p-5">
          <div className="flex items-center justify-between mb-3">
            <span
              style={{
                fontSize: 11,
                color: "#6b6b6b",
                textTransform: "uppercase",
                letterSpacing: "0.08em",
                fontWeight: 500,
              }}
            >
              Zonas Activas
            </span>
            <div className="h-8 w-8 rounded-md bg-blue-50 flex items-center justify-center">
              <Activity size={16} className="text-blue-600" />
            </div>
          </div>
          <div
            style={{
              fontSize: 28,
              fontWeight: 700,
              color: "#000",
              fontVariantNumeric: "tabular-nums",
            }}
          >
            12
          </div>
          <div className="mt-1" style={{ fontSize: 12, color: "#10b981" }}>
            <span className="font-medium">+2</span> esta semana
          </div>
        </div>

        <div className="bg-white border border-[#e5e5e5] rounded-lg p-5">
          <div className="flex items-center justify-between mb-3">
            <span
              style={{
                fontSize: 11,
                color: "#6b6b6b",
                textTransform: "uppercase",
                letterSpacing: "0.08em",
                fontWeight: 500,
              }}
            >
              Cámaras Online
            </span>
            <div className="h-8 w-8 rounded-md bg-green-50 flex items-center justify-center">
              <Camera size={16} className="text-green-600" />
            </div>
          </div>
          <div
            style={{
              fontSize: 28,
              fontWeight: 700,
              color: "#000",
              fontVariantNumeric: "tabular-nums",
            }}
          >
            38
          </div>
          <div className="mt-1" style={{ fontSize: 12, color: "#6b6b6b" }}>
            de <span className="font-medium">42</span> totales
          </div>
        </div>

        <div className="bg-white border border-[#e5e5e5] rounded-lg p-5">
          <div className="flex items-center justify-between mb-3">
            <span
              style={{
                fontSize: 11,
                color: "#6b6b6b",
                textTransform: "uppercase",
                letterSpacing: "0.08em",
                fontWeight: 500,
              }}
            >
              Alertas Pendientes
            </span>
            <div className="h-8 w-8 rounded-md bg-red-50 flex items-center justify-center">
              <AlertTriangle size={16} className="text-red-600" />
            </div>
          </div>
          <div
            style={{
              fontSize: 28,
              fontWeight: 700,
              color: "#000",
              fontVariantNumeric: "tabular-nums",
            }}
          >
            6
          </div>
          <div className="mt-1" style={{ fontSize: 12, color: "#ef4444" }}>
            <span className="font-medium">3</span> críticas
          </div>
        </div>

        <div className="bg-white border border-[#e5e5e5] rounded-lg p-5">
          <div className="flex items-center justify-between mb-3">
            <span
              style={{
                fontSize: 11,
                color: "#6b6b6b",
                textTransform: "uppercase",
                letterSpacing: "0.08em",
                fontWeight: 500,
              }}
            >
              Cumplimiento Global
            </span>
            <div className="h-8 w-8 rounded-md bg-purple-50 flex items-center justify-center">
              <ShieldCheck size={16} className="text-purple-600" />
            </div>
          </div>
          <div
            style={{
              fontSize: 28,
              fontWeight: 700,
              color: "#000",
              fontVariantNumeric: "tabular-nums",
            }}
          >
            93%
          </div>
          <div className="mt-1" style={{ fontSize: 12, color: "#10b981" }}>
            <span className="font-medium">+2.1%</span> vs ayer
          </div>
        </div>
      </div>

      {/* Placeholder for more content */}
      <div className="bg-white border border-[#e5e5e5] rounded-lg p-8 text-center">
        <div
          style={{
            fontSize: 15,
            fontWeight: 600,
            color: "#000",
            marginBottom: 4,
          }}
        >
          Panel de monitoreo en tiempo real
        </div>
        <p style={{ fontSize: 13, color: "#6b6b6b" }}>
          Los gráficos y estadísticas detalladas estarán disponibles en la
          próxima iteración.
        </p>
      </div>
    </div>
  );
};
