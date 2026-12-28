# Series de Tiempo Aplicadas. Una visión para Finanzas.

**Autor:** Mtro. Pablo Sánchez, Centro Universitario de Guadalajara, Universidad de Guadalajara

Libro interactivo en español sobre **series de tiempo** con enfoque en **Finanzas**, construido con [Jupyter Book v2](https://jupyterbook.org) (motor MyST). Sigue la línea editorial de [*Machine Learning Causal*](https://github.com/rvgomezdiaz/mlcausal), del Dr. Raúl Vladimir Gómez Díaz.

## Declaración de asistencia de IA

Este repositorio y su estructura editorial son desarrollados con **asistencia de inteligencia artificial**, bajo la dirección académica, autoría, revisión y responsabilidad del Mtro. Pablo Sánchez.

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

## Uso local

1. Crea y activa un entorno virtual (Python 3.12 recomendado; Jupyter Book v2 requiere Node.js):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Inicia el servidor de vista previa local:

```bash
jupyter book start
```

3. Compila el sitio HTML ejecutando los notebooks:

```bash
jupyter book build --html --execute
```

## Publicación en GitHub Pages

1. En GitHub, ve a **Settings → Pages**.
2. En **Build and deployment → Source**, selecciona **GitHub Actions**.
3. Cada `push` a `main` compilará el libro y lo publicará en `https://jpablo-sanchez.github.io/Series-de-tiempo-aplicadas-a-finanzas/`.
