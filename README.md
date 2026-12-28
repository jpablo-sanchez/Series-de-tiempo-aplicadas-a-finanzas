# Series de Tiempo Aplicadas. Una visión para Finanzas.

**Autor:** Mtro. Pablo Sánchez, Centro Universitario de Guadalajara, Universidad de Guadalajara

Libro interactivo en español sobre **series de tiempo** con enfoque en **Finanzas**, construido con [Jupyter Book v2](https://jupyterbook.org) (motor MyST).

## Estructura del proyecto

```text
Series-de-tiempo-aplicadas-a-finanzas/
├── .github/workflows/deploy.yml   # Compilación y despliegue en GitHub Pages
├── myst.yml                       # Configuración principal y tabla de contenidos
├── requirements.txt               # Dependencias de Python y Jupyter Book v2
├── references.bib                 # Bibliografía en formato BibTeX
├── index.md                       # Portada del libro
├── preliminar/                    # Prefacio, cómo usar el libro, datos y software
├── introduccion.md                # Introducción. Pronosticar para decidir
├── parte-1/                       # Caps. 1–6 (Fundamentos y diagnóstico)
├── parte-2/                       # Caps. 7–12 (Pronóstico con ARIMA y ETS)
├── parte-3/                       # Caps. 13–18 (Volatilidad y alertas)
├── parte-4/                       # Caps. 19–22 (Integración y comunicación)
├── apendices/                     # Apéndices A–F
├── datos/                         # Bases simuladas y el código que las genera
└── figuras/                       # Figuras de los capítulos y el código que las genera
```

## Trabajar en tu computadora

Hacen falta Python 3.12 o posterior y Node.js.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter book start                      # vista previa mientras editas
jupyter book build --html --execute     # versión final, con los cuadernos ejecutados
```

## Publicación

Cada cambio en `main` se compila y se publica solo en <https://jpablo-sanchez.github.io/Series-de-tiempo-aplicadas-a-finanzas/>.

---

<sub>Contenidos basados en las clases impartidas por el autor. Estructura, redacción y código elaborados con asistencia de inteligencia artificial.</sub>
