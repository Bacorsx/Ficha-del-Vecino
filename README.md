# Ficha del Vecino

Diseño previo a la codificación de **Ficha del Vecino**, un sistema municipal para que los vecinos reporten problemas del barrio con una foto (con ubicación GPS y hora), un inspector los verifique en terreno y el caso se siga hasta su solución. Hoy la unidad municipal registra estos requerimientos en una planilla Excel.

> **Estado:** versión 4, borrador para revisión. Aún no hay código de la aplicación: este repositorio contiene el diseño que se valida con el municipio antes de programar.

## Qué hay en el repositorio

| Ruta | Contenido |
| --- | --- |
| [`index.html`](index.html) | Documento de diseño completo: revisión, casos de uso, dirección del dato, proceso del caso, **27 procesos BPMN dibujados**, estados y transiciones formales, reglas de negocio, modelo y diccionario de datos, roles, arquitectura, escala de comuna a región, interoperabilidad (Open311 y eventos), integridad de la evidencia, analítica e IA, indicadores, referentes, hoja de ruta y decisiones pendientes. |
| [`prototipo/index.html`](prototipo/index.html) | Prototipo navegable de las 27 pantallas (vecino, inspector, unidad municipal, jefatura, contratista, autoridades, auditoría, administración). Funciona sin conexión. |
| [`bpmn/`](bpmn) | Los 27 procesos en BPMN 2.0 (`.bpmn`), que se abren en Bizagi Modeler, Camunda Modeler o bpmn.io. |
| [`bpmn.html`](bpmn.html) | Visor interactivo de los BPMN, con zoom (necesita internet para cargar el visor). |
| [`diagramas/`](diagramas) | Fuentes PlantUML: casos de uso, estados, clases, componentes, despliegue y contexto (DFD nivel 0). |
| [`prototipo/fuentes/`](prototipo/fuentes) | Fuentes de cada pantalla del prototipo (`*.dc.html`) y `canvas.json`. |
| [`prototipo/herramientas/`](prototipo/herramientas) | Script que arma el prototipo en un solo archivo. |

## Cómo verlo

- **En el computador:** descarga el repositorio y abre `index.html` en el navegador. Desde ahí hay enlaces al prototipo y a cada proceso BPMN.
- **En GitHub Pages:** en *Settings → Pages*, elige la rama `main` y la carpeta raíz (`/`). El documento queda en `https://bacorsx.github.io/Ficha-del-Vecino/` y el prototipo en `.../prototipo/`.

## Cómo revisar

El documento parte con la sección **Revisión antes de codificar**: una tabla con los temas, quién debe revisarlos y dónde están. Cada punto se responde con *de acuerdo*, *cambiar* (diciendo qué) o *no sabemos* (diciendo quién sabe). Cada proceso BPMN trae además una pregunta concreta para la unidad municipal.

Para dejar comentarios se pueden usar los *Issues* del repositorio, uno por tema o por proceso (por ejemplo: `BPMN 19 – motivos de devolución`).

## Regenerar los archivos

Requiere Python 3.10 o superior (sin librerías externas).

```bash
# Procesos BPMN: crea los .bpmn, bpmn/index.json, bpmn/procesos.js
# y vuelve a dibujar los diagramas dentro de index.html
python bpmn/_generar_bpmn.py

# Prototipo: une las pantallas de prototipo/fuentes en prototipo/index.html
python prototipo/herramientas/build.py prototipo/fuentes prototipo/index.html
```

Para cambiar un proceso, edita su especificación en `bpmn/_generar_bpmn.py`; las descripciones y preguntas de revisión de cada proceso están en `bpmn/_bpmn_svg.py`. Los `.puml` se dibujan con PlantUML (por ejemplo, la extensión de VS Code o plantuml.com).

## Datos

Todos los nombres, RUT, direcciones, casos y cifras son **de ejemplo**: ninguno corresponde a personas reales. Los roles, categorías, plazos y reglas son una propuesta inicial que debe validar la unidad municipal.

## Contexto

Proyecto de INACAP, vinculación con el medio.
