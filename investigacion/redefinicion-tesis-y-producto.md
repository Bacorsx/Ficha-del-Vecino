# Redefinición de la tesis y del producto

Fecha: 11 de diciembre de 2026. Consolida lo investigado en esta carpeta. Es un documento de planificación: no modifica el diseño publicado (index.html v4).

## 0. Decisiones tomadas en la investigación

| # | Decisión | Por qué | Documento |
| --- | --- | --- | --- |
| 1 | No competir en reportes vecinales ni en el estado del pavimento con IA | Ya resueltos: SOSAFE, VECI STGO, WhatsApp con IA, vialytics (más de 1.000 municipios) | [mercado-y-posicionamiento.md](mercado-y-posicionamiento.md) |
| 2 | Ámbito: **ejecución de obras públicas subnacionales** | 812 términos anticipados por $1,02 billones en Chile; problema masivo en Brasil, Colombia y Perú; nadie ofrece gestión preventiva | [pivote-ambito.md](pivote-ambito.md) |
| 3 | Posicionamiento: **gestión preventiva para quien ejecuta o financia**, no control ni anticorrupción | Evita competir con contralorías y encaja con la narrativa sin culpas | [competencia-internacional-obras.md](competencia-internacional-obras.md) |
| 4 | Arquitectura **multipaís** sobre OCDS y OC4IDS | Cada país es un conector, no un producto nuevo | Ídem |
| 5 | La Ficha del Vecino se mantiene como **módulo de terreno** | 81 % de las obras de la región no tiene avance físico actualizado; las obras monitoreadas por ciudadanos terminan 7 % más (Tá de Pé) | [verificacion-datos-obras.md](verificacion-datos-obras.md) |
| 6 | **Separar datos académicos y comerciales** | GEO-CGR prohíbe el uso comercial; el OCDS es CC0 | Ídem |
| 7 | La contribución va más allá de "predecir" | VigIA (Bogotá) ya predice retrasos por contrato | [competencia-internacional-obras.md](competencia-internacional-obras.md) |
| 8 | El fin último se mantiene: **decidir el gasto** | Se pasa de presupuesto aprobado a presupuesto **ejecutable** | — |

## Parte A — Tesis

### A1. Título

> **"Alerta temprana de término anticipado en obras públicas subnacionales mediante aprendizaje automático sobre datos abiertos de contratación y evidencia de terreno: caso Chile, piloto en la Región de Coquimbo"**

### A2. Problema

Entre 2015 y 2025, 812 contratos de obra pública en Chile terminaron antes de tiempo por $1,02 billones, y las obras recontratadas sufrieron 17 meses de retraso promedio. Las entidades que financian y ejecutan conocen el problema **cuando ya ocurrió**:
- los registros oficiales están desactualizados (en la Región de Coquimbo, 81 % de las obras sin avance físico registrado);
- las señales de riesgo están dispersas entre Mercado Público, el Banco Integrado de Proyectos y el terreno.

No existe en Chile una herramienta que estime el riesgo **desde la adjudicación** y lo actualice con evidencia de terreno.

### A3. Pregunta de investigación

¿Es posible identificar, al momento de la adjudicación, las obras públicas subnacionales con alto riesgo de término anticipado usando solo datos abiertos? ¿Mejora esa identificación al incorporar evidencia de terreno estructurada?

### A4. Objetivos

**General:** diseñar, construir y evaluar un artefacto de alerta temprana que estime el riesgo de término anticipado de obras públicas subnacionales, integrando datos abiertos de contratación, documentos procesados con IA y evidencia de terreno.

**Específicos:**
1. Construir un conjunto de datos unificado de obras públicas chilenas (2015–2026), uniendo GEO-CGR, OCDS de ChileCompra, el BIP y el SINIM mediante el código de Mercado Público y el código BIP.
2. Entrenar y comparar modelos de clasificación del riesgo de término anticipado al momento de la adjudicación, con explicaciones interpretables.
3. Implementar la extracción con LLM de campos clave desde documentos no estructurados (bases, actas, resoluciones) y medir su exactitud.
4. Prototipar el módulo de terreno (Ficha del Vecino para obras) y evaluar en un piloto acotado si la evidencia de terreno aporta información que el registro oficial no tiene.
5. Evaluar la portabilidad del modelo a otro país con datos OCDS.

### A5. Hipótesis

| Id | Hipótesis | Métrica y umbral | Prioridad |
| --- | --- | --- | --- |
| **H6** | Las variables disponibles al adjudicar permiten priorizar las obras que terminarán antes de tiempo | AUC-ROC ≥ 0,75 y que el **10 % de mayor riesgo concentre al menos el 40 % de los términos anticipados** (*lift* ≥ 4), con validación temporal | **Núcleo** |
| **H1** | Un LLM extrae plazos, montos, número de oferentes y causal de término desde los documentos | Exactitud por campo ≥ 90 % sobre una muestra etiquetada a mano | **Núcleo** |
| **H8** | Un modelo entrenado con datos de Chile mantiene su capacidad de priorizar en otro país con OCDS | Caída del AUC ≤ 0,10 tras recalibrar (Colombia, SECOP) | Diferenciadora |
| **H7** | La evidencia de terreno detecta obras detenidas que el registro oficial no muestra | % de obras observadas en terreno cuyo estado difiere del registro (descriptivo) | Piloto acotado |

H7 se plantea **descriptiva** para no depender de un convenio: el estudiante observa obras visibles desde la vía pública, con fotos sin personas ni patentes, y compara con lo que muestra GEO-CGR.

### A6. Datos

| Fuente | Rol | Licencia o uso |
| --- | --- | --- |
| GEO-CGR (SISGEOB) | **Etiquetas**: término anticipado y paralización; tipología, mandante, plazos | Uso institucional o académico permitido; uso comercial prohibido. Se cita y se evalúa pedir autorización a la Contraloría |
| OCDS de ChileCompra | **Variables tempranas**: oferentes, presupuesto frente a lo adjudicado, plazos, comprador, proveedor, historial | CC0 |
| Documentos de Mercado Público | Entrada para H1 | Verificar licencia |
| BIP / Sistema Nacional de Inversiones | Reevaluaciones, recomendación técnica | Público |
| SINIM, BCN, brechas de SUBDERE | Capacidad del municipio (dependencia del FCM, población, ruralidad) | Público |
| SECOP (Colombia), en OCDS | H8 | Verificar licencia |

**Datos personales:** se excluyen el RUN y los nombres de inspectores y personas naturales (Ley 19.628 y Ley 21.719).

### A7. Variables candidatas (disponibles al adjudicar)

- **Competencia:** n.º de oferentes, ofertas descalificadas, licitaciones previas desiertas para el mismo proyecto o código BIP.
- **Precio:** diferencia entre lo adjudicado y el presupuesto oficial, y oferta anormalmente baja.
- **Proveedor:** antigüedad, n.º de obras activas en paralelo, términos anticipados previos (a nivel de empresa), tamaño.
- **Obra:** tipología, monto, plazo, monto por día de plazo, modalidad (suma alzada o serie de precios), financiamiento (propio u otro organismo), multicomuna.
- **Entidad:** tipo (municipio, GORE, servicio), tamaño y dependencia del FCM, carga simultánea de obras, ruralidad.
- **Contexto:** año, estacionalidad, eventos (temporales, pandemia).

Se evita la fuga de información: no se usan el monto vigente, el avance ni las modificaciones posteriores a la adjudicación en el modelo base.

### A8. Método

- **Design Science Research:** problema, artefacto, evaluación y comunicación.
- **CRISP-DM** para cada modelo.
- **Modelos:** regresión logística (línea base, interpretable), *gradient boosting* (LightGBM o XGBoost) y, opcionalmente, análisis de supervivencia si se reconstruyen las fechas.
- **Desbalance de clases** (cerca de 0,5 a 1 % de positivos): ponderación de clases, AUC-PR y *lift* por decil.
- **Explicación:** SHAP, traducido a frases simples para el usuario no técnico.
- **Validación:**
  - temporal: entrenar con 2015–2021 y probar con 2022–2025;
  - por región: entrenar sin Coquimbo y probar en Coquimbo;
  - contraste cualitativo con los 29 proyectos con dificultades informados por el GORE.

### A9. Alcance

**Dentro:** dataset unificado nacional, modelo de riesgo, extracción con LLM, prototipo web del tablero de riesgo y prototipo móvil del registro en terreno, piloto descriptivo en Coquimbo y prueba de portabilidad.

**Fuera:** operación con entidades reales, integración en producción con el SISGEOB, recomendación de presupuesto completa (solo un prototipo de "presupuesto ejecutable" como trabajo futuro) y otros países en producción.

### A10. Entregables

1. Dataset unificado y documentado (solo para uso académico, por la licencia).
2. Repositorio con el *pipeline* reproducible.
3. Modelo y reporte de evaluación.
4. Prototipo funcional: tablero de riesgo y app de terreno.
5. Documento de tesis y artículo corto (p. ej., para *Data & Policy*, la revista donde se publicó VigIA).

### A11. Cronograma tentativo (2 semestres)

| Mes | Actividad |
| --- | --- |
| 1 | Marco teórico, estado del arte (VigIA, nPlan, Tá de Pé), autorización académica |
| 2–3 | Extracción y unión de datos (GEO-CGR, OCDS, BIP, SINIM) y análisis descriptivo, incluida la brecha de actualización |
| 4–5 | Modelos H6, validación temporal, SHAP |
| 6 | H1: muestra etiquetada y evaluación de extracción con LLM |
| 7–8 | Prototipo del tablero y de la app de terreno; piloto H7 |
| 9 | H8: portabilidad con SECOP |
| 10 | Redacción, artículo y defensa |

## Parte B — Producto (emprendimiento)

### B1. Propuesta de valor

> **"Sepa a tiempo qué obras están en riesgo, confirme en terreno cómo van y asigne el presupuesto a lo que realmente se puede ejecutar."**

Nombre de trabajo de la plataforma: por definir. **Ficha del Vecino** queda como nombre del módulo de terreno y canal vecinal.

### B2. Clientes y usuarios

| Rol | Ejemplo | Qué obtiene |
| --- | --- | --- |
| **Comprador principal** | Gobierno Regional: División de Presupuesto e Inversión, Unidad de Control | Semáforo de la cartera FNDR/FRIL, alertas tempranas, informe trimestral automático |
| Segundo comprador | Municipio: SECPLAN, DOM | Riesgo de sus licitaciones, registro de avance, cumplimiento con el SISGEOB |
| Comprador sectorial | Servicios con muchas obras (JUNJI, SERVIU, Arquitectura) | Ídem, a escala nacional |
| Canal internacional | BID (MapaInversiones), CAF, Banco Mundial | Módulo predictivo y de terreno para sus programas |
| Usuario de terreno | Inspector técnico, vecinos | App sin conexión, evidencia y reporte de "obra detenida" |

### B3. Módulos del producto

| Módulo | Función | Reutiliza del diseño actual |
| --- | --- | --- |
| **1. Conectores** | OCDS y OC4IDS por país; SISGEOB o BIP con autorización del cliente; importación de planillas | Interoperabilidad v4 (eventos, webhooks, Open311 → OCDS) |
| **2. Ingesta documental con IA** | Lee bases, actas, resoluciones, modificaciones y estados de pago | Módulo de ingesta ya planificado |
| **3. Motor de riesgo** | Puntaje por obra al adjudicar y actualizado con eventos, con explicación en lenguaje simple | Analítica en capas bronce, plata y oro |
| **4. Ficha del Vecino para obras** | Registro de avance con foto, fecha, GPS y hash, sin conexión; reporte vecinal; visita disparada por riesgo | Ficha del Vecino (evidencia, integridad, máquina de estados) |
| **5. Tableros y alertas** | Cartera por comuna, región y servicio; alertas al ejecutor primero | Tableros multicomuna |
| **6. Presupuesto ejecutable** (etapa 3) | Asignación de cartera ajustada por riesgo de ejecución y brechas de SUBDERE | Motor de decisión de gasto planificado |

**Nueva máquina de estados de la obra** (reemplaza la del reclamo como objeto principal):
`en licitación → adjudicada → contratada → en ejecución → (paralizada) → terminada antes de tiempo | recepcionada → liquidada`, más `recontratada` como rama.

### B4. Estrategia de datos (cumpliendo licencias)

- **Modelo comercial** entrenado con OCDS (CC0) más los datos que **cada cliente** aporta: sus propios registros del SISGEOB, contratos y estados de pago, con autorización en el contrato de servicio.
- **No** se usa GEO-CGR comercialmente. Se explora un **convenio de colaboración con la Contraloría**: el producto ayuda a las entidades a mantener actualizado el SISGEOB, que es lo que la Contraloría pidió.
- Las etiquetas comerciales se construyen con documentos públicos de Mercado Público extraídos con IA (verificar licencia) y con la información de los clientes.
- En cada país nuevo se revisa la licencia antes de entrenar.

### B5. Modelo de ingresos (hipótesis a validar)

- **Suscripción anual por entidad**, según el tamaño de la cartera (n.º de obras activas o monto).
- **Licencia regional:** el GORE paga e incluye a todas sus comunas como unidades técnicas. Resuelve la capacidad desigual de las comunas pequeñas.
- **Implementación y conector** por país o servicio.
- **Núcleo abierto** opcional: indicadores y conectores OCDS abiertos; plataforma de gestión, terreno y decisión pagada.
- **Retorno:** una sola obra rescatada evita meses de retraso y sobrecostos de recontratación que pueden superar el 50 %.

### B6. Etapas

| Etapa | Entregable | Validación |
| --- | --- | --- |
| **0. Tesis** | Prototipo, modelo académico, evidencia | Defensa y artículo |
| **1. MVP comercial** | Motor de riesgo con OCDS (CC0) y tablero; app de terreno | Entrevistas con exfuncionarios; demo con comunas ficticias |
| **2. Piloto** | Un GORE o una asociación de municipios por Compra Pública de Innovación o un programa GovTech | Comparar alertas con lo ocurrido en un año |
| **3. Escala Chile** | Más GORE y servicios sectoriales; presupuesto ejecutable | Contratos plurianuales |
| **4. Internacional** | Perú, luego Colombia y después Brasil (vía multilaterales) | Primer contrato fuera de Chile |

### B7. Financiamiento

Semilla Inicia de CORFO (hasta unos $17 millones) en la etapa 1; Start-Up Chile en su línea GovTech; FIC-R en alianza con una universidad; convocatorias de CAF o BID Lab para la etapa 4.

### B8. Riesgos principales

| Riesgo | Mitigación |
| --- | --- |
| Licencias de datos | Separación académico/comercial; datos del cliente; convenio con la Contraloría |
| VigIA u otro actor se convierte en producto | Diferenciarse con terreno, ingesta, multipaís y gestión; avanzar en Chile |
| Las contralorías desarrollan lo propio | Ser complemento del ejecutor y proveedor de datos de calidad para ellas |
| Venta pública lenta | Pilotos GovTech y de innovación; multilaterales para otros países |
| Pocos positivos o datos de mala calidad | Métricas de priorización (*lift*) en vez de precisión; medir y mostrar la calidad del dato como valor |

## Parte C — Cambios futuros al diseño actual (cuando termine la planificación)

| Artefacto | Cambio |
| --- | --- |
| index.html (v4 → v5) | Reenfocar el problema en la ejecución de obras; agregar el motor de riesgo, los conectores OCDS y la máquina de estados de la obra; mantener la Ficha del Vecino como módulo |
| clases.puml | Agregar Obra, ContratoObra, Licitacion, Oferente, Proveedor, EventoContrato, PuntajeRiesgo, RegistroAvance |
| componentes.puml | Agregar conectores OCDS/OC4IDS, el motor de riesgo y la ingesta documental |
| BPMN | Agregar licitación de obra, estado de pago, término anticipado, recontratación y visita disparada por riesgo |
| README | Nueva descripción y estado |

Recordatorio: los cambios v4 de index.html, los PlantUML y el README siguen **sin commit** en el repositorio.
