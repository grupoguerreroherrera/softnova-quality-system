"""
calcular_indicadores.py
========================

Script de cálculo automatizado de los tres indicadores clave de calidad
propuestos para el caso SoftNova S.A.S., basados en ISO 9001:2015 (cláusula
9.1.3, análisis y evaluación de datos) e ISO/IEC 25010:2011 (modelo de
calidad del producto software).

Indicadores implementados:
    KPI-01  Defect Density        =  Σ(defectos) × 1000 / LOC
    KPI-02  Defect Leakage        =  defectos_producción × 100 / defectos_totales
    KPI-03  % Cumplimiento ISO    =  cláusulas_OK × 100 / cláusulas_totales

Uso:
    python calcular_indicadores.py data/sprints_softnova.csv
    python calcular_indicadores.py data/sprints_softnova.csv --formato json
    python calcular_indicadores.py data/sprints_softnova.csv --export reporte.html

Autor:  Juan Felipe Guerrero Urueña
Curso:  Pruebas y Calidad del Software · 7° Ingeniería de Software
        Tecnológica del Oriente — 2026
Licencia: MIT
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import List, Optional


# ─────────────────────────────────────────────────────────────────────────────
# MODELO DE DATOS
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class SprintData:
    """Datos de un sprint específico. Refleja las columnas esperadas en el CSV."""
    sprint_id: str
    fecha_cierre: str
    loc_total: int                    # líneas de código del producto
    defectos_internos: int            # detectados durante QA, antes del release
    defectos_produccion: int          # reportados por usuarios post-release
    clausulas_iso_ok: int             # cláusulas ISO 9001 que se cumplen
    clausulas_iso_total: int          # cláusulas evaluadas (típicamente 7 a 10)

    @property
    def defectos_totales(self) -> int:
        return self.defectos_internos + self.defectos_produccion


@dataclass
class KpiResult:
    """Resultado de los 3 KPIs para un sprint."""
    sprint_id: str
    fecha: str
    defect_density: float             # def por KLOC
    defect_leakage_pct: float         # % de defectos que escaparon
    iso_compliance_pct: float         # % de cláusulas cumplidas

    # Evaluación contra metas (semáforo)
    dd_status: str
    dl_status: str
    iso_status: str


# ─────────────────────────────────────────────────────────────────────────────
# METAS DE LOS INDICADORES (configurables — alineadas con el informe entregado)
# ─────────────────────────────────────────────────────────────────────────────

META_DEFECT_DENSITY = 2.0       # def / KLOC — meta a 6 meses
META_DEFECT_LEAKAGE = 10.0      # % — meta a 6 meses
META_ISO_COMPLIANCE = 90.0      # % — umbral mínimo para certificación


# ─────────────────────────────────────────────────────────────────────────────
# CÁLCULO DE INDICADORES
# ─────────────────────────────────────────────────────────────────────────────

def calcular_defect_density(defectos: int, loc: int) -> float:
    """KPI-01: Defect Density por cada 1.000 líneas de código.

    Fórmula: DD = Σdefectos × 1000 / LOC

    Args:
        defectos: total de defectos detectados (internos + producción).
        loc:      líneas de código del producto.

    Returns:
        Densidad de defectos por KLOC, redondeada a 2 decimales.
    """
    if loc <= 0:
        raise ValueError("LOC debe ser > 0 para calcular Defect Density")
    return round((defectos * 1000) / loc, 2)


def calcular_defect_leakage(def_produccion: int, def_total: int) -> float:
    """KPI-02: Defect Leakage como porcentaje.

    Fórmula: DL = def_produccion × 100 / def_total

    Args:
        def_produccion: defectos reportados por usuarios.
        def_total:      total de defectos (internos + producción).

    Returns:
        Porcentaje de fuga al cliente, redondeado a 2 decimales.
    """
    if def_total <= 0:
        return 0.0
    return round((def_produccion * 100) / def_total, 2)


def calcular_iso_compliance(clausulas_ok: int, clausulas_total: int) -> float:
    """KPI-03: % de Cumplimiento ISO 9001:2015.

    Fórmula: %C = cláusulas_OK × 100 / cláusulas_totales

    Args:
        clausulas_ok:    cláusulas evaluadas como conformes.
        clausulas_total: cláusulas evaluadas en la auditoría.

    Returns:
        Porcentaje de cumplimiento, redondeado a 2 decimales.
    """
    if clausulas_total <= 0:
        raise ValueError("clausulas_total debe ser > 0")
    return round((clausulas_ok * 100) / clausulas_total, 2)


def evaluar_status(valor: float, meta: float, menor_es_mejor: bool = True) -> str:
    """Devuelve un semáforo simple según la distancia a la meta.

    Args:
        valor:          valor real medido.
        meta:           valor objetivo.
        menor_es_mejor: True si reducir el valor es bueno (defectos).
                        False si aumentar el valor es bueno (cumplimiento).
    """
    if menor_es_mejor:
        if valor <= meta:
            return "VERDE — meta cumplida"
        elif valor <= meta * 1.5:
            return "AMARILLO — cerca de la meta"
        else:
            return "ROJO — lejos de la meta"
    else:
        if valor >= meta:
            return "VERDE — meta cumplida"
        elif valor >= meta * 0.7:
            return "AMARILLO — cerca de la meta"
        else:
            return "ROJO — lejos de la meta"


def procesar_sprint(sprint: SprintData) -> KpiResult:
    """Aplica los 3 KPI a un sprint y devuelve el resultado consolidado."""
    dd = calcular_defect_density(sprint.defectos_totales, sprint.loc_total)
    dl = calcular_defect_leakage(sprint.defectos_produccion, sprint.defectos_totales)
    iso = calcular_iso_compliance(sprint.clausulas_iso_ok, sprint.clausulas_iso_total)

    return KpiResult(
        sprint_id=sprint.sprint_id,
        fecha=sprint.fecha_cierre,
        defect_density=dd,
        defect_leakage_pct=dl,
        iso_compliance_pct=iso,
        dd_status=evaluar_status(dd, META_DEFECT_DENSITY, menor_es_mejor=True),
        dl_status=evaluar_status(dl, META_DEFECT_LEAKAGE, menor_es_mejor=True),
        iso_status=evaluar_status(iso, META_ISO_COMPLIANCE, menor_es_mejor=False),
    )


# ─────────────────────────────────────────────────────────────────────────────
# I/O — LECTURA DEL CSV Y SALIDAS EN MÚLTIPLES FORMATOS
# ─────────────────────────────────────────────────────────────────────────────

def leer_sprints_csv(ruta: Path) -> List[SprintData]:
    """Lee el archivo de sprints. Soporta separadores ',' y ';'."""
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

    # Detección sencilla de separador
    with ruta.open(encoding="utf-8") as f:
        primera_linea = f.readline()
        sep = ";" if primera_linea.count(";") > primera_linea.count(",") else ","

    sprints: List[SprintData] = []
    with ruta.open(encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=sep)
        for row in reader:
            sprints.append(SprintData(
                sprint_id=row["sprint_id"].strip(),
                fecha_cierre=row["fecha_cierre"].strip(),
                loc_total=int(row["loc_total"]),
                defectos_internos=int(row["defectos_internos"]),
                defectos_produccion=int(row["defectos_produccion"]),
                clausulas_iso_ok=int(row["clausulas_iso_ok"]),
                clausulas_iso_total=int(row["clausulas_iso_total"]),
            ))
    return sprints


def imprimir_tabla(resultados: List[KpiResult]) -> None:
    """Imprime un dashboard en consola."""
    print()
    print("=" * 90)
    print("  DASHBOARD DE INDICADORES DE CALIDAD · SoftNova S.A.S.")
    print(f"  Generado: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 90)
    print()
    cabecera = f"  {'SPRINT':<10} {'FECHA':<12} {'DD':>8} {'DL %':>8} {'ISO %':>8}   ESTADO GLOBAL"
    print(cabecera)
    print("  " + "─" * 86)
    for r in resultados:
        verde = sum(s.startswith("VERDE") for s in (r.dd_status, r.dl_status, r.iso_status))
        if verde == 3:
            global_st = "✓ TODOS EN VERDE"
        elif verde >= 1:
            global_st = "⚠ ATENCIÓN: revisar amarillos/rojos"
        else:
            global_st = "✗ CRÍTICO: acción inmediata"
        print(f"  {r.sprint_id:<10} {r.fecha:<12} "
              f"{r.defect_density:>8.2f} {r.defect_leakage_pct:>8.2f} "
              f"{r.iso_compliance_pct:>8.2f}   {global_st}")
    print()
    print("  Metas: DD ≤ {:.1f} def/KLOC · DL ≤ {:.0f}% · ISO ≥ {:.0f}%".format(
        META_DEFECT_DENSITY, META_DEFECT_LEAKAGE, META_ISO_COMPLIANCE))
    print("=" * 90)
    print()


def exportar_json(resultados: List[KpiResult]) -> str:
    return json.dumps([asdict(r) for r in resultados], indent=2, ensure_ascii=False)


def exportar_html(resultados: List[KpiResult]) -> str:
    """Genera un reporte HTML autocontenido."""
    filas = "\n".join(
        f"""        <tr>
          <td>{r.sprint_id}</td><td>{r.fecha}</td>
          <td class="num">{r.defect_density:.2f}</td>
          <td class="num">{r.defect_leakage_pct:.2f}%</td>
          <td class="num">{r.iso_compliance_pct:.2f}%</td>
          <td class="status">{r.dd_status}</td>
          <td class="status">{r.dl_status}</td>
          <td class="status">{r.iso_status}</td>
        </tr>"""
        for r in resultados
    )
    return f"""<!doctype html>
<html lang="es"><head>
<meta charset="utf-8">
<title>Dashboard KPIs · SoftNova S.A.S.</title>
<style>
  body {{ font-family: Inter, system-ui, sans-serif; max-width: 1100px;
         margin: 40px auto; padding: 0 20px; color: #0F172A; background: #F8FAFC; }}
  h1 {{ color: #1E40AF; border-bottom: 3px solid #3B82F6; padding-bottom: 8px; }}
  table {{ width: 100%; border-collapse: collapse; background: white;
           box-shadow: 0 1px 3px rgba(0,0,0,0.1); border-radius: 6px;
           overflow: hidden; }}
  th {{ background: #1E3A8A; color: white; padding: 12px; text-align: left;
        font-size: 12px; letter-spacing: 1px; text-transform: uppercase; }}
  td {{ padding: 10px 12px; border-bottom: 1px solid #E5E7EB; font-size: 14px; }}
  td.num {{ text-align: right; font-family: 'JetBrains Mono', monospace; }}
  td.status {{ font-size: 12px; }}
  tr:nth-child(even) td {{ background: #F1F5F9; }}
  .meta {{ font-size: 13px; color: #64748B; margin-top: 16px; }}
</style></head>
<body>
  <h1>Dashboard de KPIs · SoftNova S.A.S.</h1>
  <p class="meta">Generado: {datetime.now().strftime('%Y-%m-%d %H:%M')}
     · Metas: DD ≤ {META_DEFECT_DENSITY:.1f} def/KLOC ·
     DL ≤ {META_DEFECT_LEAKAGE:.0f}% · ISO ≥ {META_ISO_COMPLIANCE:.0f}%</p>
  <table>
    <thead><tr>
      <th>Sprint</th><th>Fecha</th>
      <th>KPI-01 DD</th><th>KPI-02 DL</th><th>KPI-03 ISO</th>
      <th>Estado DD</th><th>Estado DL</th><th>Estado ISO</th>
    </tr></thead>
    <tbody>
{filas}
    </tbody>
  </table>
  <p class="meta">Reporte generado por <code>calcular_indicadores.py</code>.
     Tecnológica del Oriente · Pruebas y Calidad del Software · 2026</p>
</body></html>"""


# ─────────────────────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────────────────────

def main() -> int:
    p = argparse.ArgumentParser(
        description="Calcula los 3 KPIs de calidad para el caso SoftNova S.A.S.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Ejemplo:\n  python calcular_indicadores.py data/sprints_softnova.csv"
    )
    p.add_argument("csv_path", type=Path,
                   help="Ruta al CSV con datos de sprints.")
    p.add_argument("--formato", choices=["tabla", "json"], default="tabla",
                   help="Formato de salida en consola (default: tabla).")
    p.add_argument("--export", type=Path,
                   help="Exporta a un archivo HTML (extensión .html).")
    args = p.parse_args()

    try:
        sprints = leer_sprints_csv(args.csv_path)
    except (FileNotFoundError, KeyError, ValueError) as e:
        print(f"[ERROR] {e}", file=sys.stderr)
        return 1

    if not sprints:
        print("[AVISO] No se encontraron datos en el CSV.", file=sys.stderr)
        return 1

    resultados = [procesar_sprint(s) for s in sprints]

    if args.formato == "tabla":
        imprimir_tabla(resultados)
    else:
        print(exportar_json(resultados))

    if args.export:
        args.export.write_text(exportar_html(resultados), encoding="utf-8")
        print(f"[OK] Reporte HTML exportado a {args.export}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
