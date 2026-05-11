# 🧭 SoftNova Quality System

> Sistema de gestión de la calidad para el caso académico **SoftNova S.A.S.** basado en
> **ISO 9001:2015** y el modelo de calidad **ISO/IEC 25010**.  Anexo operativo del estudio
> de caso AA1 — Unidad 3 — Pruebas y Calidad del Software.

[![ISO 9001:2015](https://img.shields.io/badge/ISO%209001-2015-1E40AF?style=flat-square)](https://www.iso.org/standard/62085.html)
[![ISO/IEC 25010](https://img.shields.io/badge/ISO%2FIEC-25010-3B82F6?style=flat-square)](https://iso25000.com/index.php/normas-iso-25000/iso-25010)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-22D3EE?style=flat-square)](LICENSE)
[![Tecnológica del Oriente](https://img.shields.io/badge/Tecnológica%20del%20Oriente-2026-0B1B2D?style=flat-square)](https://www.tecnologicadeloriente.edu.co)

---

## 🎯 ¿Qué es esto?

Este repositorio acompaña al informe académico **"Auditoría de calidad y uso de indicadores
en SoftNova S.A.S."** entregado en el séptimo semestre de Ingeniería de Software de la
Tecnológica del Oriente. Mientras que el PDF es el análisis del caso, este repo es **la
caja de herramientas operativas** que harían falta para implementar lo propuesto en un
escenario real:

- 📊 **Dashboard Excel** con los 3 KPIs propuestos (Defect Density, Defect Leakage, % ISO).
  Fórmulas en vivo, formato condicional con semáforos y gráfico de tendencia.
- 🐍 **Script Python** que calcula los 3 indicadores desde un CSV de sprints y exporta a
  consola, JSON o HTML.
- 📝 **Plantilla DOCX** de Plan de Acción Correctiva ISO 9001 cláusula 10.2, lista para
  imprimir y diligenciar.
- 📄 **Informe PDF** ejecutivo final (5 páginas + portada) en `docs/`.

> El enfoque del repo es el mismo que usaría un consultor de calidad real: documentos
> reusables, basados en estándares, listos para auditoría.

---

## 🗺️ Mapa del repositorio

```mermaid
graph LR
    A[softnova-quality-system] --> B[📄 docs/]
    A --> C[📊 indicators/]
    A --> D[📝 templates/]
    A --> E[🎨 diagrams/]

    B --> B1[informe-ejecutivo.pdf]
    C --> C1[calcular_indicadores.py]
    C --> C2[dashboard_indicadores.xlsx]
    C --> C3[data/sprints_softnova.csv]
    D --> D1[plan_accion_correctiva.docx]
    E --> E1[fig1_ishikawa.svg]
    E --> E2[fig2_pdca.svg]
    E --> E3[fig3_dashboard.svg]

    style A fill:#1E40AF,stroke:#1E3A8A,color:#FFFFFF
    style B fill:#3B82F6,stroke:#1E40AF,color:#FFFFFF
    style C fill:#3B82F6,stroke:#1E40AF,color:#FFFFFF
    style D fill:#3B82F6,stroke:#1E40AF,color:#FFFFFF
    style E fill:#3B82F6,stroke:#1E40AF,color:#FFFFFF
```

```
softnova-quality-system/
├── README.md                                   ← este archivo
├── LICENSE                                     ← MIT
├── .gitignore
│
├── docs/
│   └── informe-ejecutivo.pdf                   ← entregable académico AA1 U3
│
├── indicators/
│   ├── calcular_indicadores.py                 ← script Python ejecutable
│   ├── dashboard_indicadores.xlsx              ← plantilla Excel con fórmulas
│   └── data/
│       └── sprints_softnova.csv                ← datos de muestra (8 sprints)
│
├── templates/
│   └── plan_accion_correctiva.docx             ← plantilla ISO 9001 — 10.2
│
└── diagrams/
    ├── fig1_ishikawa.svg                       ← causa-raíz dark mode
    ├── fig2_pdca.svg                           ← ciclo PDCA con cláusulas
    └── fig3_dashboard.svg                      ← tablero KPIs
```

---

## 📊 Los 3 KPIs implementados

```mermaid
graph TB
    subgraph Indicadores["Indicadores propuestos"]
        K1["<b>KPI-01</b><br/>Defect Density<br/><br/>def/KLOC<br/>Meta ≤ 2.0"]
        K2["<b>KPI-02</b><br/>Defect Leakage<br/><br/>% al cliente<br/>Meta ≤ 10%"]
        K3["<b>KPI-03</b><br/>Cumplim. ISO 9001<br/><br/>% cláusulas OK<br/>Meta ≥ 90%"]
    end
    style K1 fill:#1E40AF,stroke:#1E3A8A,color:#FFFFFF
    style K2 fill:#0E7490,stroke:#06B6D4,color:#FFFFFF
    style K3 fill:#5B21B6,stroke:#7C3AED,color:#FFFFFF
```

| KPI | Fórmula | Responsable | Frecuencia | Meta |
|-----|---------|-------------|------------|------|
| **KPI-01** Defect Density | `Σdefectos × 1000 / LOC` | Líder de QA | Por sprint | ≤ 2.0 def/KLOC |
| **KPI-02** Defect Leakage | `def_producción × 100 / def_total` | QA Engineer + Soporte | Mensual | ≤ 10 % |
| **KPI-03** Cumplim. ISO 9001 | `cláus_OK × 100 / cláus_totales` | Auditor interno | Trimestral | ≥ 90 % |

---

## 🚀 Inicio rápido

### Requisitos

- Python 3.9 o superior
- Microsoft Excel, LibreOffice Calc o Google Sheets (para abrir el .xlsx)
- Microsoft Word, LibreOffice Writer o Google Docs (para abrir el .docx)

### Calcular indicadores desde Python

```bash
# Clona el repositorio
git clone https://github.com/grupoguerreroherrera/softnova-quality-system.git
cd softnova-quality-system

# Ejecuta el cálculo sobre los datos de muestra
python3 indicators/calcular_indicadores.py indicators/data/sprints_softnova.csv

# Exporta un reporte HTML
python3 indicators/calcular_indicadores.py indicators/data/sprints_softnova.csv \
    --export reporte_kpis.html

# Salida en JSON (útil para integrar con CI/CD)
python3 indicators/calcular_indicadores.py indicators/data/sprints_softnova.csv \
    --formato json
```

Salida esperada:

```
==========================================================================================
  DASHBOARD DE INDICADORES DE CALIDAD · SoftNova S.A.S.
  Generado: 2026-05-11 23:15
==========================================================================================

  SPRINT     FECHA              DD     DL %    ISO %   ESTADO GLOBAL
  ──────────────────────────────────────────────────────────────────────────────────────
  SP-2026-01 2026-01-15       0.96    16.00    30.00   ⚠ ATENCIÓN: revisar amarillos/rojos
  SP-2026-02 2026-01-29       1.31    21.43    30.00   ⚠ ATENCIÓN: revisar amarillos/rojos
  ...
  SP-2026-08 2026-04-23       0.54    12.50    80.00   ⚠ ATENCIÓN: revisar amarillos/rojos

  Metas: DD ≤ 2.0 def/KLOC · DL ≤ 10% · ISO ≥ 90%
==========================================================================================
```

### Usar el dashboard Excel

1. Abrir `indicators/dashboard_indicadores.xlsx`.
2. Ir a la hoja **"Datos sprints"** y agregar una fila por cada sprint cerrado.
3. La hoja **"Dashboard"** se recalcula sola y muestra el sprint más reciente con
   semáforos (verde / amarillo / rojo).
4. La hoja **"Histórico"** incluye un gráfico de tendencia automático.
5. La hoja **"Configuración"** permite cambiar las metas globales.

### Diligenciar un Plan de Acción Correctiva

1. Abrir `templates/plan_accion_correctiva.docx`.
2. Completar las seis secciones siguiendo la cláusula 10.2 de ISO 9001:2015:
   - Identificación del caso
   - Descripción de la no conformidad
   - Análisis de causa raíz (5 porqués)
   - Plan de acciones correctivas
   - Verificación de eficacia (mínimo 2 puntos de control)
   - Cierre con firmas

---

## 🧩 Cómo encaja con el ciclo PDCA

```mermaid
graph LR
    P["<b>P</b> Planificar<br/>ISO 6.1, 6.2"] --> D["<b>D</b> Hacer<br/>ISO 7, 8"]
    D --> C["<b>C</b> Verificar<br/>ISO 9.1, 9.2, 9.3"]
    C --> A["<b>A</b> Actuar<br/>ISO 10.1, 10.2"]
    A --> P

    P -.uso.-> P1["📋 Definir política<br/>+ matriz de riesgos"]
    D -.uso.-> D1["📊 dashboard_indicadores.xlsx<br/>📝 Registro de defectos"]
    C -.uso.-> C1["🐍 calcular_indicadores.py<br/>📈 Tendencia histórica"]
    A -.uso.-> A1["📑 plan_accion_correctiva.docx<br/>✅ Verificación de eficacia"]

    style P fill:#1E40AF,stroke:#1E3A8A,color:#FFFFFF
    style D fill:#0891B2,stroke:#06B6D4,color:#FFFFFF
    style C fill:#7C3AED,stroke:#5B21B6,color:#FFFFFF
    style A fill:#0E7490,stroke:#06B6D4,color:#FFFFFF
```

---

## 📚 Marco normativo aplicado

| Norma | Cláusulas utilizadas | Propósito en este repo |
|-------|---------------------|------------------------|
| **ISO 9001:2015** | 6.1, 6.2, 9.1.3, 9.2, 9.3, 10.2 | Sistema de gestión, auditoría interna, indicadores, acciones correctivas |
| **ISO/IEC 25010:2011** | Modelo de calidad del producto | Marco para los KPIs (eficacia, fiabilidad, mantenibilidad) |
| **Ciclo PDCA** (Shewhart-Deming) | Las 4 fases | Estructura del plan de mejora continua |

---

## 🎓 Contexto académico

| | |
|---|---|
| **Asignatura** | Pruebas y Calidad del Software |
| **Unidad** | III · Mejora continua y retrospectivas |
| **Actividad** | AA1 — Estudio de caso: Auditoría de calidad y uso de indicadores |
| **Estudiante** | Juan Felipe Guerrero Urueña |
| **Programa** | Ingeniería de Software · 7° semestre |
| **Docente** | Carlos Carrascal Avendaño |
| **Institución** | Tecnológica del Oriente · Bucaramanga · Colombia |
| **Año** | 2026 |

### Continuidad técnica con entregas previas

Este trabajo se conecta con las dos entregas anteriores de la asignatura:

- **AA1 U2** — [taller-aa1-u2-pruebas-calidad](https://github.com/grupoguerreroherrera/taller-aa1-u2-pruebas-calidad) · Diseño de scripts de prueba automatizados (Selenium + JUnit + MockMvc).
- **AA2 U2** — [ggh-suite-aa2-u2](https://github.com/grupoguerreroherrera/ggh-suite-aa2-u2) · Automatización con JUnit, Selenium y Postman en pipelines CI/CD.

El sistema de KPIs propuesto aquí se alimenta naturalmente con los reportes Surefire y
JaCoCo que ya produce el pipeline de GitHub Actions del repo `ggh-suite-aa2-u2`.

---

## 🛠️ Stack técnico

- **Python 3.9+** — script de cálculo de indicadores
- **openpyxl** — generación del dashboard Excel con fórmulas y formato condicional
- **python-docx** — generación de la plantilla de acción correctiva
- **Mermaid.js** — diagramas en este README
- **SVG / dark mode** — diagramas técnicos del informe (Ishikawa, PDCA, dashboard)
- **ReportLab + Libre Baskerville + Inter** — composición del PDF académico final

---

## 📄 Licencia

Este proyecto se distribuye bajo licencia MIT. Ver [`LICENSE`](LICENSE) para detalles.

Las plantillas y el código aquí incluidos pueden reutilizarse libremente en otros
proyectos académicos o profesionales, siempre que se mantenga la atribución de autoría.

---

## 🙋 Autor

**Juan Felipe Guerrero Urueña**
CEO · Grupo Empresarial Guerrero Herrera · Bucaramanga, Colombia
🎓 Ingeniería de Software · 7° semestre · Tecnológica del Oriente · 2026
🌐 [grupoguerreroherrera.com](https://www.grupoguerreroherrera.com/)
💼 [GitHub: @grupoguerreroherrera](https://github.com/grupoguerreroherrera)

---

<sub>Documento técnico-académico — Bucaramanga, Santander · Colombia · 2026</sub>
