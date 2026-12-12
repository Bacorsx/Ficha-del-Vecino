# Mercado, competencia y posicionamiento — tesis y emprendimiento

Fecha: 11 de diciembre de 2026. Se apoya en los documentos anteriores de esta carpeta.

## 1. Mapa de mercado

### 1.1 Chile

| Actor | Qué hace | Modelo | Lectura |
| --- | --- | --- | --- |
| **SOSAFE / Instagis** | App vecinal centrada en seguridad, más plataforma territorial para municipios | Gratis para el vecino; licencias a municipios. Hasta 2019: [más de US$2,8 millones en ventas a municipios y servicios](https://ciperchile.cl/2019/09/11/alguien-te-mira-asi-funciona-el-gigante-de-las-campanas-politicas-que-controla-sosafe/), varias por trato directo; [más de 30 comunas](https://www.df.cl/df-mas/punto-de-partida/el-despegue-internacional-de-sosafe-con-miras-a-ee-uu-y-mexico) | Ocupa el canal "vecino reporta". Tiene una arista política (CIPER), lo que es un **riesgo reputacional** si se compite en lo mismo |
| **VECI STGO** (Municipalidad de Santiago, 2025) | App municipal propia: reportes, seguridad, trámites; IA que clasifica la foto | Desarrollo propio | Las comunas grandes desarrollan lo suyo ([Meganoticias](https://www.meganoticias.cl/nacional/507205-municipio-santiago-lanzo-inedita-aplicacion-veci-stgo-28-11-2025.html)) |
| **ANZIZA** (Puerto Varas, 2026) | Denuncias ambientales por WhatsApp con IA; meta de bajar la respuesta de 10 a 5 días | Startup vía GovTech Connect | El **canal WhatsApp con IA ya es commodity** ([El Desconcierto](https://eldesconcierto.cl/hoja-ruta/puerto-varas-suma-ia-via-whatsapp-recibir-denuncias-ambientales-y-responderlas-la-mitad-del-tiempo-n5464399)) |
| La Serena | WhatsApp con IA para consultas | Propio o proveedor | Lo mismo |
| MejorMunicipio, Gobcity y otros | Reportes georreferenciados, gestión municipal | Startups | Fragmentado, poca escala visible |
| SMC, CAS Chile | ERP municipal: finanzas, personal, patentes | Licencia y soporte | **No compiten en el territorio**: son integración, no rivales |
| SUBDERE SIFIM / SGM | ERP financiero estatal gratuito | Estatal | Fuente de datos y socio, no rival |

**Conclusión para Chile:** el canal de reportes vecinales está **saturado** (SOSAFE, apps propias, WhatsApp con IA). **No hay un actor visible** en:
1. estado medido del territorio (condición de veredas, pavimento y equipamiento) con IA;
2. control de contratos de mantención con evidencia;
3. vínculo entre falencias y presupuesto o priorización de inversión.

### 1.2 Referentes internacionales (validan que hay mercado)

| Empresa | Segmento | Escala y señales |
| --- | --- | --- |
| **vialytics** (Alemania) | Estado del pavimento con IA a partir de un **celular montado en vehículos municipales** | [Más de 1.000 municipios](https://www.traffictechnologytoday.com/?p=11186) y unos US$19 millones levantados ([CB Insights](https://www.cbinsights.com/company/vialytics/financials)). Suscripción según los km de red |
| **RoadBotics** (EE. UU.) | Evaluación de pavimento con IA | [Adquirida](https://www.cbinsights.com/company/roadbotics/alternatives-competitors); proyecto con Carnegie Mellon ([CMU](https://www.cee.engineering.cmu.edu/news/2025/07/17-ai-road-maintenance.html)) |
| **Colab** (Brasil) | Reportes vecinales más gestión de servicios urbanos | [Más de 100 ciudades](https://www.colab.com.br/en/somos-colab/); gratis para el ciudadano, pagado por la prefeitura. Planea levantar más de US$10 millones |
| **SeeClickFix / CivicPlus** (EE. UU.) | Gestión de solicitudes vecinales (311) | [Adquirida por CivicPlus en 2019](https://www.govtech.com/biz/civicplus-acquires-311-software-company-seeclickfix.html); se integra con Cityworks |
| **OpenGov** (EE. UU.) | Presupuesto, compras, gestión de activos | [Más de 1.000 entidades](https://Www.Wikipedia.org/wiki/OpenGov); [compró Cartegraph](https://news.bloomberglaw.com/mergers-and-acquisitions/cox-backed-opengov-to-buy-government-software-maker-cartegraph) (activos y órdenes de trabajo); adquirida por Cox en 2024 |
| **ClearGov** (EE. UU.) | Presupuesto municipal y planificación de capital | [Adquisiciones sucesivas](https://www.businesswire.com/news/home/20220607005113/en/ClearGov-Announces-Acquisition-Of-CityGrows-Platform) |

**Lectura:** el mercado maduro se ordenó en tres capas que **terminan consolidándose**:
- reportes vecinales (311): SeeClickFix, Colab;
- activos y estado: vialytics, Cartegraph;
- presupuesto: OpenGov, ClearGov.

OpenGov compró Cartegraph justamente para **unir activos con presupuesto**. Esa integración es la tesis de este proyecto, y en Latinoamérica nadie la ofrece.

## 2. Diagnóstico estratégico

- **No competir donde está saturado.** El canal vecinal (Ficha del Vecino) se mantiene como módulo, pero **se integra** con lo que cada comuna ya tiene (WhatsApp, OIRS, SOSAFE) por API u Open311. No se vende como la novedad.
- **La cuña es "estado + evidencia":** medir el estado del territorio sin depender del reclamo y controlar el trabajo de cuadrillas y contratistas con evidencia. Ataca problemas con costo visible:
  - juicios por falta de servicio;
  - multas no cobradas;
  - pagos sin respaldo;
  - indicadores de SUBDERE sin datos.
- **El destino es el presupuesto:** cuando hay estado y costos, se recomienda el gasto. Eso es lo que más valor tiene, pero es lo más lento de vender, así que se construye **sobre** la cuña.

## 3. Mejor solución para la tesis

### Título de trabajo

> **"Estimación del gasto de mantención territorial municipal a partir del estado observado mediante visión computacional y costos unitarios de compras públicas: piloto en la Región de Coquimbo"**

### Alcance reducido (núcleo de ML)

| Componente | Método | Datos públicos | Hipótesis |
| --- | --- | --- | --- |
| **M1. Índice de condición** de veredas y calzadas (más microbasurales como clase extra) | Detección y segmentación (YOLO o similar) sobre imágenes callejeras; agregado por tramo y hexágono H3 | Mapillary (licencia CC-BY-SA), video propio capturado con celular, datasets públicos de daño vial (RDD2022) para preentrenar | **H3:** el índice se correlaciona con la inspección manual (ρ ≥ 0,7) |
| **M2. Costos unitarios** | Extracción con LLM y OCR de órdenes de compra y bases; clasificación de partidas | Mercado Público (API con ticket gratuito), cuentas públicas | **H1/H2:** extracción con al menos 90 % de exactitud y F1 de 0,85 |
| **M3. Brecha de gasto** | Gasto necesario (estado × costo unitario × criticidad) frente al gasto histórico (SINIM), con un modelo jerárquico por comunas pares | SINIM, BCN, Estudio de Brechas Comunales | **H4/H5:** la brecha estimada explica observaciones posteriores (CGR, juicios) mejor que el promedio histórico |

**Fuera del núcleo de la tesis** (sí en el producto): Ficha del Vecino completa, la alerta temprana de proyectos regionales (H6, queda como trabajo futuro) y los tableros nacionales.

**Método:** Design Science Research (construir y evaluar el artefacto) más CRISP-DM para cada modelo.

**Validación:**
- inspección manual en una muestra de tramos de 2 a 3 comunas: una urbana (Coquimbo u Ovalle), una mixta y una rural;
- contraste con las brechas oficiales de SUBDERE;
- *backtesting* nacional con SINIM.

**Por qué es una buena tesis:**
- la contribución no es obvia: une visión, extracción documental y economía del gasto;
- se puede evaluar con datos públicos;
- no depende de que un municipio firme algo antes de defenderla.

## 4. Mejor solución para el emprendimiento

### Propuesta de valor (una línea)

> **"Sepa en qué estado está su comuna, cuánto cuesta mantenerla y demuestre cada trabajo realizado."**

### Producto por etapas

| Etapa | Producto | Comprador | Dolor que resuelve |
| --- | --- | --- | --- |
| **0. Gratis y público** | Tablero regional con datos públicos (SINIM, brechas de SUBDERE, costos de Mercado Público) | GORE (vitrina) | Visión comparada sin pedir nada a los municipios |
| **1. Cuña** | **Recorrido con celular** en vehículo municipal, índice de condición y mapa de prioridades; app de cuadrillas sin conexión con evidencia | Municipio (DOM, Aseo y Ornato, jurídico) | Juicios por falta de servicio, priorización de bacheo y veredas, evidencia ante contratistas |
| **2. Control de contratos** | Órdenes de trabajo con plazos, fotos y cálculo de multa; respaldo para pagar | Municipio (Finanzas, Control, inspección técnica) | Multas no cobradas, pagos sin respaldo, observaciones de la CGR |
| **3. Decisión de gasto** | Recomendación de presupuesto de mantención y fichas para el FRIL | Alcaldía, SECPLAN, concejo; GORE | Presupuesto por inercia, postulación desigual |
| **4. Región** | Tablero regional y alerta de proyectos regionales | GORE | Inversión trabada |

La Ficha del Vecino está presente desde la etapa 1 como canal de entrada, e integra los canales que ya existen.

### Modelo de ingresos (hipótesis a validar)

- **SaaS anual por comuna** según el tamaño de la red vial o la población, con tres tramos.
- **Servicio de levantamiento** opcional para comunas sin vehículo o personal (por km recorrido).
- **Convenio regional:** el GORE financia la adhesión de comunas pequeñas, por ejemplo con un programa FNDR o una transferencia, para que las de menor capacidad no queden fuera.
- **Precios de referencia:** se definen con entrevistas y cotizaciones. No hay precios públicos de vialytics ni de SeeClickFix. Ancla interna: el costo debe ser menor que **una** indemnización típica por falta de servicio en la región (entre $7 y $28 millones) o que las multas que el sistema ayuda a cobrar.

### Tamaño de la oportunidad

- Gasto en servicios comunitarios de las 15 comunas de Coquimbo en 2023: **unos $96.400 millones al año** (SINIM y BCN).
- Una mejora de eficiencia de **1 %** equivale a unos **$964 millones al año** en la región, muy por encima del costo esperado del software. Es el argumento de retorno.
- País: 345 municipios. Los referentes muestran que el modelo escala: vialytics con más de 1.000 municipios y Colab con más de 100 ciudades.

### Vías de compra

| Vía | Uso |
| --- | --- |
| **Compra Ágil** (montos bajos; verificar el tope vigente en UTM tras la reforma a la Ley 19.886) | Pilotos pequeños por comuna |
| **Compra Pública de Innovación**: "Contratos para la Innovación" y "Diálogos Competitivos" ([ChileCompra CPI](https://www.chilecompra.cl/cpi/)) | Desarrollo conjunto con el GORE o una asociación de municipios. La nueva política 2027-2028 se aprueba en diciembre de 2026 |
| **Convenio marco de servicios TI y nube**, incluido SaaS (licitación [2239-2-LR26](https://www.chilecompra.cl/?p=56232)) | Escalar sin licitar en cada comuna, si se logra entrar como proveedor |
| **Licitación pública** | Contratos plurianuales |
| Asociaciones de municipios (región, Choapa, rurales) | Compra o postulación conjunta |

Nota: desde 2024 el trato directo está muy restringido. No se debe diseñar la estrategia en torno a él.

### Financiamiento del emprendimiento

| Fuente | Monto o uso |
| --- | --- |
| [CORFO Semilla Inicia](https://www.chileatiende.gob.cl/fichas/67002-semilla-inicia) | Hasta unos $17 millones (85 % del proyecto), para idea o prototipo; convocatorias regionales |
| CORFO Semilla Expande | Hasta unos $40 millones, con ventas |
| [Start-Up Chile, línea GovTech](https://www.chilecompra.cl/?p=57760) | Aceleración; ChileCompra participó como jurado del Demo Day Escala GovTech |
| GovTech Connect, Open GovTech de Providencia ([bases 2025](https://providencia.cl/provi/site/docs/20260105/20260105131408/bases_open_govtech_2025.pdf)) | **Pilotos con municipios**: valida el producto antes de vender |
| FIC-R Coquimbo | En alianza con una universidad o centro de I+D (verificar la elegibilidad de INACAP) |

## 5. Ventajas defendibles

1. **Datos propios acumulados:** historial de estado por tramo y costos unitarios reales. Ningún competidor local lo tiene, y mejora con cada comuna.
2. **Calibración para Chile:** tipos de pavimento, veredas, microbasurales, categorías del SINIM y del Estudio de Brechas Comunales.
3. **Integración con el sistema estatal:** SGM, SIFIM, Mercado Público, SUBDERE. Se presenta como **complemento del Estado**, no como un reemplazo.
4. **Diseño para comunas rurales y pequeñas:** funciona sin conexión, con bajo costo y celular. Es donde los grandes no llegan.
5. **Narrativa sin culpas** (ver [problemas-adicionales-y-enfoque.md](problemas-adicionales-y-enfoque.md)): el producto hace ver bien a la autoridad.

## 6. Riesgos y mitigación

| Riesgo | Mitigación |
| --- | --- |
| Ciclo de venta largo y político | Tablero gratuito primero; pilotos vía GovTech o CPI; calzar con los hitos de la cuenta pública, el ARI y la formulación del presupuesto |
| Elecciones y cambio de autoridades | Vender a nivel técnico (DOM, SECPLAN) y regional; el dato pertenece al municipio |
| Asociación con un competidor políticamente expuesto | Mantener neutralidad y gobernanza clara de datos |
| Poca cobertura de Mapillary en comunas rurales | Captura propia con celular en vehículos municipales (modelo vialytics) |
| Datos personales (Ley 21.719) | Difuminar rostros y patentes en el dispositivo; minimizar datos; evaluación de impacto |
| Comunas grandes que desarrollan lo propio (VECI) | Ofrecer API y capa de análisis; integrarse en vez de reemplazar |
| Dependencia de una persona fundadora o estudiante | Documentación y arquitectura abierta; alianza con INACAP o una universidad |

## 7. Próximos pasos sugeridos (sin contactar autoridades)

1. **Prueba de factibilidad de M1:** medir la cobertura de Mapillary en Coquimbo, La Serena y Ovalle, y grabar 5 a 10 km propios de prueba.
2. **Prueba de M2:** pedir un *ticket* de la API de Mercado Público y extraer costos unitarios de bacheo, veredas, luminarias y microbasurales de la región.
3. **Entrevistas de descubrimiento** con exfuncionarios municipales o profesionales del rubro (no autoridades en ejercicio), para validar el dolor y los precios.
4. Postular a **Semilla Inicia** o a un programa GovTech con el prototipo de la etapa 1.
5. Actualizar el [index.html](../index.html) del diseño cuando termine la planificación (hoy sigue en v4 sin commit).
