# Pivote de ámbito — buscar dónde no existe solución

Fecha: 11 de diciembre de 2026.

**Motivo:** medir el estado del pavimento y las veredas con IA ya está resuelto (vialytics, RoadBotics, con más de 1.000 municipios), y los reportes vecinales están saturados (SOSAFE, VECI STGO, WhatsApp con IA). Se buscan ámbitos sin solución, usando lo ya investigado.

## 1. Ámbitos candidatos y si ya existe solución

| # | Ámbito | ¿Existe solución? | Evidencia | Veredicto |
| --- | --- | --- | --- | --- |
| A | **Alerta temprana de paralización y término anticipado de obras públicas subnacionales** (municipios y GORE) | **No.** Hay registros (SISGEOB de la CGR, Banco Integrado de Proyectos, Chile Indica, Gestor de Contratos de Mercado Público), pero **nada predictivo**. En Perú tampoco: INFOBRAS registra y solo hay propuestas académicas de ML | Ver sección 2 | **Recomendado** |
| B | Asistente para formular proyectos (fichas IDI, metodologías del Sistema Nacional de Inversiones) | **Parcial:** [ACHM-IA](https://www.achm.cl/wp-content/uploads/2025/12/Banco-Proyectos-AChM.pdf) (Asociación Chilena de Municipalidades y SEIN Consultoría) es un banco de proyectos con búsqueda inteligente, asistente conversacional, ficha técnica y georreferenciación, para reutilizar proyectos | Revisado el contenido del PDF | Descartar como núcleo; posible **integración** |
| C | Control de contratos de servicios (multas, inspección técnica) | Sin producto visible; los ERP no lo cubren bien | Contraloría: Chillán, Ñuñoa, Los Lagos | Viable, pero más pequeño; puede ser módulo de A |
| D | Presupuesto municipal basado en datos | Existe afuera (OpenGov, ClearGov), no en Chile | Mercado de EE. UU. | Lento de vender; queda como **destino** |
| E | Catastro de daños después de desastres | Existe (Survey123, KoboToolbox, FIBE de SENAPRED y MDSF) | — | Descartar |
| F | Integridad de compras (conflictos de interés, colusión) | Existe: Observatorio de ChileCompra, y Alice del TCU en Brasil | [ChileCompra](https://www.chilecompra.cl/2026/05/mas-de-60-de-los-organismos-notificados-adopto-medidas-tras-deteccion-de-conflictos-de-interes-en-compras-publicas/) | Descartar (competiría con el Estado) |

## 2. Ámbito recomendado: que la inversión pública llegue a término

### 2.1 Magnitud del problema

**Nacional:** Consolidado de Información Circularizada N°17 de la Contraloría, enero de 2015 a mayo de 2025 ([CNN Chile](https://www.cnnchile.com/pais/contraloria-obras-publicas-inconclusas-recontratacion-sobrecosto-cgr/)):

| Dato | Cifra |
| --- | --- |
| Obras registradas | 166.786 |
| Contratos terminados antes de tiempo | **812, por $1,02 billones** |
| Obras paralizadas que no aparecen recontratadas | **517** |
| Obras recontratadas | 295, por $312.642 millones, con **17 meses de retraso promedio** |
| Recontrataciones con sobrecosto mayor al 50 % | 13, con un caso de 3,3 veces el valor original |

La Contraloría pidió actualizar el SISGEOB y fiscalizará estos casos. **El Estado está mirando este problema hoy.**

**Región de Coquimbo:** según el Informe Presupuestario 3/2026 del GORE ([El Mostrador](https://www.elmostrador.cl/aqui-coquimbo/2026/11/17/coquimbo-29-proyectos-regionales-con-dificultades-y-saldos-pendientes-por-4-425-millones/)):
- hay 29 iniciativas del FNDR con dificultades y $4.425 millones pendientes;
- el 69 % de ellas terminó el contrato antes de tiempo;
- la ejecución regional iba en 43 % a septiembre;
- las comunas pequeñas son las más afectadas.

**Contexto:**
- La DIPRES reconoce que las **reevaluaciones** retrasan el inicio de obras y busca reducirlas de meses a 16 días ([circular "Chile Apoya"](https://www.dipres.gob.cl/597/articles-431296_doc_pdf.pdf)).
- Hay un estudio del Banco Mundial para SUBDERE sobre gestión de la inversión subnacional ([documento](https://documents1.worldbank.org/curated/en/099210003092217849/pdf/P1731300195604089091a90fdaf9950dd30.pdf)).

**Comparación con Perú:** [2.369 obras paralizadas por 22.453 millones de soles](https://elperuano.pe/noticia/271948-contraloria-activa-el-control-preventivo-a-las-obras-publicas-paralizadas). Es un problema regional latinoamericano, lo que abre escalabilidad fuera de Chile.

### 2.2 Por qué no está resuelto

- Los sistemas actuales (Banco Integrado de Proyectos, Chile Indica, SISGEOB, Gestor de Contratos) **registran el pasado**. Nadie calcula el riesgo **antes** de que la obra se detenga.
- El GORE se define como financista: ve el problema trimestralmente y en agregado.
- Las señales están dispersas en sistemas distintos:
  - licitaciones desiertas, número de oferentes, baja temeraria (Mercado Público);
  - reevaluaciones y pérdida de la recomendación técnica favorable (Banco Integrado de Proyectos);
  - historial del contratista (otras obras terminadas antes de tiempo);
  - modificaciones de contrato y aumentos de plazo;
  - estado físico real de la obra en terreno.

### 2.3 La solución

> **Plataforma de seguimiento y alerta temprana de la inversión pública subnacional.** Combina datos abiertos y evidencia de terreno para estimar, desde la licitación, la probabilidad de que una obra se paralice o termine antes de tiempo, y sugiere qué hacer.

**Módulos, reutilizando el diseño actual:**
1. **Ingesta documental (IA):** lee bases, actas de evaluación, decretos de adjudicación, modificaciones y estados de pago (PDF y escaneos) y extrae plazos, montos, garantías, número de oferentes y aumentos.
2. **Integración de datos abiertos:** API de Mercado Público y datos abiertos de ChileCompra, informes trimestrales de los GORE (glosa presupuestaria), registro de proveedores, SINIM y Estudio de Brechas Comunales.
3. **Modelo de riesgo (ML):** probabilidad de término anticipado, paralización, licitación desierta y reevaluación. Se explica con SHAP en lenguaje simple, del tipo "riesgo alto porque hubo un solo oferente y la oferta fue 28 % bajo el presupuesto".
4. **Ficha del Vecino, como módulo de terreno de la obra:**
   - el inspector técnico registra el **avance físico** con fotos georreferenciadas y fecha (ya diseñado: evidencia, hash, sin conexión);
   - los vecinos pueden reportar "obra detenida" o "faena sin trabajadores": **señal temprana externa**;
   - **El sistema se mantiene; cambia el objeto:** de "bache en la calle" a "obra pública en ejecución".
5. **Tableros:** comuna, GORE y región, con semáforo por proyecto y cartera.
6. **Decisión de gasto (el fin último se mantiene):** se pasa de "presupuesto aprobado" a **"presupuesto ejecutable"**. La asignación anual y la cartera del FRIL se ajustan según el riesgo de ejecución de cada comuna y proyecto, y según las brechas oficiales de SUBDERE.

### 2.4 Encaje con todo lo investigado

| Requisito del usuario | Cómo se cumple |
| --- | --- |
| IA y ML no obvios | Predicción de paralización con datos administrativos; nadie lo hace en Chile ni en Perú |
| Uso de toda la información pública | Mercado Público desde 2007, informes de los GORE, Contraloría, SINIM, brechas de SUBDERE; validación externa con INFOBRAS de Perú |
| Acelerar y no burocratizar | Lee lo que ya existe; no pide formularios nuevos |
| Aceptar documentos en diversos formatos | Módulo de ingesta |
| Decidir el gasto anual | Presupuesto ejecutable y cartera ajustada por riesgo |
| Ficha del Vecino como parte del sistema | Módulo de terreno de la obra y canal vecinal |
| Nacional con piloto regional | Los datos son nacionales; el piloto es Coquimbo, con 29 casos actuales |
| Llevarlo a la gobernación | **El GORE es el comprador natural**: financia y hoy no ve |
| Sin culpar a quienes lideran | "Proteger la inversión comprometida", "llegar a término"; la causa es la complejidad del sistema, que involucra a muchas instituciones (lo dijo el propio consejero regional) |

## 3. Tesis propuesta

**Título de trabajo:**
> **"Predicción temprana de paralización y término anticipado de obras públicas subnacionales en Chile mediante aprendizaje automático sobre datos abiertos de compras públicas y evidencia de terreno: piloto en la Región de Coquimbo"**

| Elemento | Detalle |
| --- | --- |
| Unidad de análisis | Contrato de obra licitado por municipios y GORE (códigos LP, LQ, LR en Mercado Público) |
| Etiqueta (variable objetivo) | Término anticipado o paralización. Fuentes: resoluciones de término en Mercado Público, informes trimestrales de los GORE, listados de la Contraloría y extracción con IA de decretos |
| Variables tempranas | N.º de oferentes, diferencia entre la oferta y el presupuesto oficial, licitaciones desiertas previas, historial del proveedor, tamaño y capacidad técnica de la comuna (SINIM), plazo frente al monto, modificaciones en los primeros meses, tipología, ruralidad, clima o estacionalidad |
| Modelos | Línea base (regresión logística), *gradient boosting* y análisis de supervivencia (tiempo hasta el término); SHAP para explicar |
| IA generativa | Extracción con LLM de PDF (actas, decretos, modificaciones), medida con exactitud por campo (H1) |
| Hipótesis | **H6:** el modelo identifica obras que terminarán antes de tiempo con al menos un trimestre de anticipación y AUC ≥ 0,75. **H7:** agregar evidencia de terreno (Ficha del Vecino) mejora la detección frente a usar solo datos administrativos (se prueba en el piloto). **H1:** extracción documental con al menos 90 % de exactitud |
| Validación | *Backtesting* temporal (entrenar hasta 2022 y probar 2023–2025); contraste con los 29 casos de Coquimbo y con el consolidado de la Contraloría; validación externa opcional con INFOBRAS de Perú |
| Método | Design Science Research más CRISP-DM |
| Fuera de alcance | Recomendación de presupuesto completa (se deja un prototipo de "presupuesto ejecutable"), app vecinal masiva, otras regiones en producción |

**Factibilidad:** todo el entrenamiento usa datos públicos. El piloto en terreno puede hacerse con obras visibles desde la vía pública (fotos propias, sin acceso a faenas), así que no depende de un convenio para defender la tesis.

## 4. Emprendimiento

- **Propuesta de valor:** "Detecte a tiempo qué obras están en riesgo y llévelas a término."
- **Comprador principal:** GORE, mediante la División de Presupuesto e Inversión Regional o la Unidad de Control. **Segundo comprador:** municipios como unidades técnicas (SECPLAN, DOM).
- **Usuarios aliados:** consejo regional (fiscalización informada) y SUBDERE (gestión de la inversión subnacional).
- **Modelo:** suscripción regional que incluye a todas sus comunas, con la adhesión municipal gratuita financiada por el GORE, más servicios de ingesta inicial.
- **Retorno:** destrabar un solo proyecto evita meses de retraso y sobrecostos de recontratación que pueden superar el 50 %. En Coquimbo, $4.425 millones están hoy en riesgo.
- **Vías:** Compra Pública de Innovación (diálogo competitivo con un GORE), GovTech o Start-Up Chile, Semilla Inicia y FIC-R en alianza con una universidad.
- **Escala:** 16 GORE y 345 municipios en Chile, y luego Perú (con INFOBRAS como fuente de datos) y Colombia.
- **Competencia por vigilar:** que la Contraloría o la DIPRES desarrollen algo propio. Se mitiga con una posición de **complemento**: el sistema alimenta al SISGEOB y al Banco Integrado de Proyectos y no los reemplaza, y se ofrece a la Contraloría como fuente.

## 5. Qué se reutiliza del proyecto actual

| Elemento actual | Uso en el nuevo ámbito |
| --- | --- |
| Ficha del Vecino (evidencia, hash, fotos, sin conexión) | Registro del avance físico de la obra y reportes vecinales de "obra detenida" |
| Máquina de estados y transiciones (v4) | Estados del contrato de obra: licitada, adjudicada, en ejecución, paralizada, terminada antes de tiempo, recontratada, recepcionada |
| Multicomuna, regiones y RLS | Igual |
| Interoperabilidad con eventos y webhooks | Integración con Mercado Público y con los GORE |
| Analítica en capas bronce, plata y oro | Igual |
| BPMN | Hay que agregar procesos: licitación de obra, estado de pago, término anticipado, recontratación |

## 6. Siguientes verificaciones (sin contactar autoridades)

1. Revisar si los informes trimestrales de la glosa de los 16 GORE listan los proyectos con dificultades de forma comparable (ej. [Antofagasta, 2.º trimestre de 2026](https://goreantofagasta.cl/goreantofagasta/site/artic/20260309/asocfile/20260309194001/glosa_ii_trimestre_2026.pdf) y [reporte SUBDERE GORE 16.3 b)](https://www.subdere.gov.cl/sites/default/files/GORE%20-%20G16.3%20b%29%20%204%C2%B0T%202025_0.pdf)).
2. Probar la API de Mercado Público (ticket gratuito) para ver si se pueden identificar los términos anticipados.
3. Revisar el consolidado N°17 de la Contraloría completo y si publica la lista de obras.
4. Confirmar qué expone hoy públicamente el SISGEOB.
