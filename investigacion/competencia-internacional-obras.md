# Competencia internacional y diferenciación — alerta temprana de obras públicas

Fecha: 11 de diciembre de 2026. Profundiza [pivote-ambito.md](pivote-ambito.md) con dos requisitos: **vender en Chile y en otros países**, y considerar las soluciones que ya existen.

## 1. El problema es regional y masivo

| País | Magnitud | Fuente |
| --- | --- | --- |
| Chile | 812 contratos terminados antes de tiempo por $1,02 billones; 517 paralizados sin recontratar; 295 recontratados con 17 meses de retraso promedio (2015 a 2025) | [Contraloría, consolidado N°17, vía CNN Chile](https://www.cnnchile.com/pais/contraloria-obras-publicas-inconclusas-recontratacion-sobrecosto-cgr/) |
| Brasil | 11.469 de 22.621 obras con fondos federales paralizadas (**50,7 %**, abril de 2025) | [TCU, Painel de Obras Paralisadas](https://portal.tcu.gov.br/imprensa/noticias/metade-das-obras-financiadas-com-recursos-federais-estao-paradas.htm) |
| Brasil (escuelas) | 29 % de 7.453 obras de escuelas y jardines infantiles paralizadas (2017) | [Transparência Brasil](https://www.transparencia.org.br/downloads/publicacoes/RelatorioTadePe23082017.pdf) |
| Colombia | 1.970 "elefantes blancos", obras inconclusas o críticas por **67 billones de pesos colombianos** (2022 a 2026) | [Blu Radio](https://www.bluradio.com/economia/contraloria-alerta-por-77-billones-en-riesgo-y-1-800-obras-inconclusas-en-colombia-rg10) |
| Perú | 2.369 obras paralizadas, 22.453 millones de soles inmovilizados | [El Peruano](https://elperuano.pe/noticia/271948-contraloria-activa-el-control-preventivo-a-las-obras-publicas-paralizadas) |

**Lectura:** es un dolor estructural en toda Latinoamérica, con cifras oficiales de cada contraloría. Eso facilita el argumento de venta en cada país.

## 2. Mapa de competidores y soluciones existentes

### 2.1 Directamente comparables (predicción de problemas en contratos u obras)

| Solución | Qué hace | Quién | Tipo | Brecha que deja |
| --- | --- | --- | --- | --- |
| **VigIA** (Bogotá) | ML que predice **sobrecostos y retrasos** por contrato con datos de SECOP II, más índices de riesgo de irregularidades. Un trabajo de grado reporta más de 90 % de precisión | Universidad del Rosario, Universidad de los Andes y BID; seleccionado por CAF entre 89 propuestas de 11 países para la Veeduría Distrital ([Data & Policy, Cambridge 2024](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/34D04747A94A7099E3CD8B91221338ED/S263232492400083Xa.pdf/vigia-prioritizing-public-procurement-oversight-with-machine-learning-models-and-risk-indices.pdf); [U. del Rosario](https://urosario.edu.co/en/node/71961)) | Académico y piloto público, una ciudad | Orientado al **control**, no a la gestión. No tiene evidencia de terreno ni ingesta de documentos no estructurados, no es un producto comercial multipaís y no incluye la decisión de cartera o presupuesto |
| **nPlan** (Reino Unido) | ML de riesgo de cronograma para megaproyectos, entrenado con unos 750.000 proyectos; clientes como HS2 y Rail Projects Victoria | Startup, unos US$35 a 38 millones levantados ([ENR](https://enr.com/articles/55472-nplan-promises-better-risk-management-through-ai-for-11b-uk-rail-project); [Dealroom](https://app.dealroom.co/news/feed/nplan-raises-13-7m-for-ai-projects)) | Comercial, de nivel corporativo | Requiere cronogramas detallados (Primavera P6). Apunta a megaproyectos, **no a miles de obras subnacionales pequeñas**. No tiene foco en Latinoamérica |
| **Dozorro / TI Ucrania** | 40 indicadores de riesgo con ML más reportes ciudadanos sobre ProZorro | ONG ([OCP](https://open-contracting.org/?p=24853)) | Sin fines de lucro | Integridad de compras, no ejecución física |

### 2.2 Registros y transparencia (no predicen)

| Solución | Qué hace | Relación con nosotros |
| --- | --- | --- |
| **MapaInversiones** (BID) | Georreferencia y transparenta la inversión pública en Paraguay, Colombia, Costa Rica, Honduras, República Dominicana (con chatbot en la versión 2.0) y otros ([BID](https://www.iadb.org/es/temas/modernizacion-del-estado/mapainversiones)) | **Canal o socio:** le falta la capa predictiva y de terreno; se podría conectar como módulo |
| **Painel de Obras Paralisadas** (TCU, Brasil) | Tablero de obras federales paralizadas desde 2020 | Fuente de etiquetas y referencia; no predice |
| **ALICE** (TCU) | IA que analiza licitaciones para detectar riesgos | Integridad de compras (antes de la adjudicación) |
| **INFOBRAS** (Perú) | Registro nacional de obras | Fuente de datos para validar entre países |
| **ControlApp** y el centro de IA anunciado (Contraloría de Colombia) | Mapa de elefantes blancos; IA anticorrupción | Se puede consultar, pero es de control. **Riesgo:** desarrollo propio de la contraloría |
| **SISGEOB** (Contraloría de Chile), Banco Integrado de Proyectos, Chile Indica | Registros | Fuentes de datos |
| **ACHM-IA** (Asociación Chilena de Municipalidades) | Banco de proyectos municipales con búsqueda por IA | Formulación y reutilización; puede ser fuente o integración |
| **Cardinal** (Open Contracting Partnership) | Librería abierta con 10 indicadores de alerta sobre datos estándar de contratación (OCDS) ([OCP](https://www.open-contracting.org/2024/06/12/cardinal-an-open-source-library-to-calculate-public-procurement-red-flags/)) | **Se reutiliza** como fuente de variables (es código abierto) |

### 2.3 Monitoreo ciudadano (valida la evidencia de terreno)

| Solución | Resultado |
| --- | --- |
| **Tá de Pé** (Transparência Brasil) | App para enviar fotos de obras de escuelas y jardines infantiles. **Las obras monitoreadas por ciudadanos tuvieron 7 % más probabilidad de terminarse**. Unas 10.700 descargas y 347 alertas a 2019 ([Transparência Brasil](https://www.transparencia.org.br/projetos/ta-de-pe-works)). Es una ONG, no predice y no está integrada a la gestión |

**Lectura:** Tá de Pé demuestra que la **evidencia de terreno tiene efecto causal medible**, lo que justifica la Ficha del Vecino como parte del sistema. VigIA demuestra que **la predicción por contrato es factible** con datos abiertos. **Nadie combina ambas cosas** y las convierte en herramienta de **gestión** para quien ejecuta o financia.

### 2.4 Software de la constructora (otro segmento)

Procore, Oracle Aconex y Primavera, InEight y Trimble: gestionan la obra **desde el contratista**. No compiten; son posibles fuentes de datos cuando la entidad exige reportes.

## 3. Habilitador clave para vender en varios países: estándares abiertos

- **OCDS (estándar de datos de contratación abierta):** Chile publica en OCDS desde 2018, con API y descargas masivas bajo licencia CC0. Cubre más de 3,7 millones de procesos de 850 organismos, todas las modalidades salvo la Compra Ágil ([registro OCP](https://data.open-contracting.org/en/publication/144)).
- **Desde el 12 de diciembre de 2024**, la reforma a la Ley de Compras obliga a publicar en formatos abiertos **también la gestión de contratos** ([OGP, compromiso CL0062](https://www.opengovpartnership.org/members/chile/commitments/CL0062/)). Esto puede habilitar las etiquetas de término anticipado y modificaciones, y debe verificarse.
- **ChileCompra prepara una nueva versión de su API** (consulta pública de diciembre de 2025 a febrero de 2026; lanzamiento esperado en el segundo trimestre de 2026).
- **OC4IDS y el estándar de datos de infraestructura de CoST** (proyecto más contrato): Latinoamérica es la región con más miembros de CoST (Honduras, Guatemala, Panamá, Ecuador, entre otros) ([CoST](https://b20-dev.baselgovernance.org/explore/initiatives/1510)).
- **Otros países con OCDS:** Colombia (SECOP), Paraguay, Ecuador y República Dominicana (donde se usó Cardinal), México y otros.

> **Decisión de arquitectura:** el núcleo del producto lee **OCDS y OC4IDS**, no el formato propio de cada país. Cada país nuevo es un **conector** más un recalibrado del modelo, no un producto nuevo. Esto es lo que permite vender afuera.

## 4. Posicionamiento diferenciado

### 4.1 Frase

> **"Gestión preventiva de carteras de obras públicas: detectar a tiempo qué obras están en riesgo, verificarlo en terreno y decidir dónde poner el presupuesto para que las obras se terminen."**

### 4.2 Cinco diferenciadores frente a lo que existe

| # | Diferenciador | Frente a |
| --- | --- | --- |
| 1 | **Para quien ejecuta o financia** (GORE, municipio, ministerio, gobierno subnacional), no para el auditor. Lenguaje de gestión y no de sanción, coherente con la narrativa sin culpas | VigIA, ALICE, Contralorías (control) |
| 2 | **Predicción, verificación en terreno y acción:** el riesgo dispara una visita o un reporte (Ficha del Vecino) y una acción sugerida | VigIA (solo predice), Tá de Pé (solo terreno) |
| 3 | **Carteras de miles de obras subnacionales pequeñas** con datos administrativos, sin exigir cronogramas detallados | nPlan (megaproyectos con cronogramas) |
| 4 | **Ingesta con IA de documentos no estructurados** (modificaciones, estados de pago, actas, informes del inspector técnico) que OCDS no trae | Todos (usan solo campos estructurados) |
| 5 | **Decisión de cartera y presupuesto ejecutable:** cuánto asignar, a qué y dónde, ajustado por riesgo de ejecución | MapaInversiones y paneles (solo muestran) |

Además: es **multipaís por diseño** (OCDS y OC4IDS), está en español y portugués, y funciona sin conexión en terreno.

### 4.3 Lo que no se debe hacer

- Competir en **integridad y anticorrupción**: ese espacio lo ocupan los Estados (ALICE, el centro de IA de la contraloría colombiana, el Observatorio de ChileCompra) y es políticamente sensible.
- Venderse como **reemplazo** de los registros oficiales (SISGEOB, INFOBRAS, SECOP): hay que alimentarlos e integrarse con ellos.

## 5. Modelo de negocio internacional

| Segmento | Comprador | Cómo se compra | Notas |
| --- | --- | --- | --- |
| Gobiernos regionales o subnacionales (GORE en Chile; gobiernos departamentales en Colombia; estados y municipios en Brasil; gobiernos regionales en Perú) | Unidad de inversión o control de gestión | Licitación, compra de innovación, convenio | **Comprador principal** |
| Municipios grandes | SECPLAN u oficina de obras | Suscripción | Segundo comprador |
| Ministerios con muchas obras (educación, salud, vivienda) | Unidad de infraestructura | Licitación | Ej. JUNJI, con 137 obras paralizadas o recontratadas según la Contraloría |
| **Multilaterales** (BID, CAF, Banco Mundial) | Programas de préstamos de inversión subnacional | Consultoría o licencia dentro de un préstamo; convocatorias de innovación (CAF eligió VigIA) | **Canal para entrar a otros países** sin licitar en cada uno |
| Contralorías y veedurías | Control | Licencia de datos o API | Secundario: no es el posicionamiento central |

**Ingresos:**
- suscripción anual por entidad, según el tamaño de la cartera (número de obras o monto);
- implementación y conector por país;
- **núcleo abierto** opcional: indicadores y conectores OCDS abiertos (genera confianza y adopción) y la plataforma de gestión, terreno y decisión pagada.

**Secuencia de expansión:**
1. Chile: piloto en la Región de Coquimbo, luego otros GORE.
2. Perú: mismo idioma, INFOBRAS, problema masivo de obras paralizadas, gobiernos regionales parecidos.
3. Colombia: SECOP en OCDS, el antecedente de VigIA ya validó el interés y hay regalías.
4. Brasil: el mercado más grande, pero requiere portugués y un socio local.

## 6. Implicancias para la tesis

Como VigIA ya mostró que se puede predecir por contrato, **la contribución tiene que ir más allá de "predecir"**:

| Hipótesis | Contribución nueva |
| --- | --- |
| **H6** Alerta temprana | Primera aplicación en Chile, a nivel subnacional, con **horizonte temporal** (análisis de supervivencia: riesgo trimestre a trimestre, no solo una clasificación final) |
| **H7** Evidencia de terreno | Agregar señales de terreno (Ficha del Vecino) mejora la detección. **No está probado en la literatura revisada**; Tá de Pé solo mide el efecto en la conclusión, no en la predicción |
| **H8 (nueva)** Portabilidad entre países | Un modelo entrenado con OCDS de Chile mantiene su desempeño, con poco recalibrado, en otro país con OCDS (Colombia, Paraguay o Perú). **Valida científicamente la venta internacional** |
| **H1** Ingesta documental | Extracción con LLM de documentos que no están en OCDS (modificaciones, términos), con al menos 90 % de exactitud |

**Prioridad recomendada para el alcance reducido:** H6 + H1 como núcleo, H8 como contribución diferenciadora (solo datos públicos) y H7 como piloto acotado o trabajo futuro, según el tiempo disponible.

## 7. Riesgos nuevos identificados

| Riesgo | Mitigación |
| --- | --- |
| VigIA u otro proyecto académico se convierte en producto | Ventaja en terreno, ingesta, multipaís y gestión; avanzar rápido en Chile, donde no está |
| Las contralorías desarrollan lo propio | Posicionarse en **gestión preventiva** del ejecutor; ofrecerles datos y no competir |
| Calidad desigual del OCDS entre países | Conectores con validación; medir la calidad de datos como parte del producto |
| Las etiquetas (término anticipado) no son públicas en algún país | Combinar fuentes: informes trimestrales, contralorías, extracción de decretos con LLM |
| Venta pública internacional lenta | Entrar por multilaterales y fondos de innovación (CAF, BID Lab) |

## 8. Próximas verificaciones

1. Descargar una muestra de OCDS de Chile y comprobar si incluye la **gestión de contratos** (término anticipado, modificaciones) tras la reforma de 2024.
2. Revisar el artículo de VigIA (variables, desempeño, limitaciones) para diseñar una comparación justa.
3. Revisar la cobertura y calidad del OCDS de Colombia, Paraguay y Perú para H8.
4. Revisar las convocatorias de CAF y BID Lab sobre gobierno digital e infraestructura.
