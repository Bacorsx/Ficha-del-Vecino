# Verificación de datos: ¿se pueden etiquetar las obras paralizadas con datos públicos?

Fecha: 11 de diciembre de 2026. Responde el punto crítico de [pivote-ambito.md](pivote-ambito.md) y [competencia-internacional-obras.md](competencia-internacional-obras.md).

## 1. Respuesta corta

| Pregunta | Respuesta |
| --- | --- |
| ¿El OCDS de Chile trae el **resultado** de la obra (término anticipado, paralización, recepción)? | **No.** Trae muy bien la **licitación y la adjudicación** (variables tempranas), pero casi nada de la ejecución |
| ¿Hay alguna fuente pública con el resultado? | **Sí: el portal GEO-CGR de la Contraloría** tiene campos de término anticipado, paralización, avance físico y financiero, recepción y liquidación, más el código de Mercado Público y del Banco Integrado de Proyectos para unir fuentes |
| ¿Se puede usar? | **Para la tesis, sí** (uso personal o institucional). **Para el emprendimiento, no directamente**: sus condiciones **prohíben el uso comercial** |
| ¿La calidad alcanza? | Las etiquetas de término anticipado existen. **El avance físico está mayoritariamente sin actualizar** (81 % en 0 en la región), lo que confirma el problema y el valor de la evidencia de terreno |

## 2. OCDS de ChileCompra

**Fuente:** [registro de datos de Open Contracting, publicación 144](https://data.open-contracting.org/en/publication/144). Período de enero de 2022 a noviembre de 2026, licencia CC0.

| Objeto | Cantidad | Lectura |
| --- | --- | --- |
| Licitaciones | 2.828.674 | Completo |
| Oferentes | 2.568.106 | Permite la variable "n.º de oferentes" |
| Adjudicaciones | 2.872.869 | Permite la "diferencia entre lo adjudicado y el presupuesto" |
| **Contratos** | **70.317** | Solo un 2,4 % de las adjudicaciones |
| **Transacciones (pagos)** | **0** | No hay estados de pago |
| **Hitos** | **0** | No hay avance |
| **Modificaciones** | **541** | Casi nada |
| Documentos | 2.788.205 | Enlaces que podrían leerse con IA |

**Prueba con un caso real:** licitación 2709-54-LQ24 de conservación de pavimentos en Ovalle, consultada en la [API OCDS](https://apis.mercadopublico.cl/OCDS/data/record/2709-54-LQ24).
- Etapas publicadas: licitación, actualizaciones, adjudicación y planificación.
- **No aparece el objeto "contracts" ni la ejecución.**
- Variables tempranas visibles: **1 solo oferente** y adjudicación por $167,8 millones frente a un presupuesto de $199,8 millones (**16 % bajo el presupuesto**). Son justo las señales de riesgo que usaría el modelo.

**Conclusión:** el OCDS sirve para las **variables explicativas** (desde la licitación), no para la **variable objetivo**. La reforma de 2024, que obliga a publicar la gestión de contratos, todavía no se refleja en el OCDS a noviembre de 2026.

## 3. GEO-CGR de la Contraloría (portal público del SISGEOB)

**Portal:** [GEO-CGR](https://www.contraloria.cl/opencgrapp/geocgr/acerca), "Control Ciudadano de Obras". Lanzado en 2014, se alimenta del SISGEOB, que llenan los propios servicios. Incluye un canal para que la ciudadanía envíe alertas y denuncias.

**Campos relevantes** (de la consulta pública por comuna que usa el mapa):

| Campo | Uso |
| --- | --- |
| `T_ANTICIPADO` | **Etiqueta**: término anticipado (−1 = no; otro valor = identificador del registro) |
| `FLAG_PARALIZADO` | **Etiqueta**: paralizada (S/N) |
| `AVANCE_FIS`, `AVANCE_FIN` | Avance físico (%) y financiero ($) |
| `RECEPCION`, `LIQUIDACION` | Cierre de la obra |
| `MONTO_CONTRATADO`, `MONTO_VIGENTE` | Detecta aumentos (modificaciones) |
| `PLAZO_EJE`, `FECHA_INI`, `FECHA_FIN`, `F_ADJUDICACION` | Plazos |
| `ID_MERCADO_PUB` | **Une con el OCDS** |
| `CODIGO_BIP` | **Une con el Banco Integrado de Proyectos** (recomendación técnica, reevaluaciones) |
| `SERV_CONTR`, `SERV_MAND`, `TIPO_FIN`, `UNIDAD_EJE` | Quién contrata, quién financia, unidad técnica |
| `CLASIFICACION`, `MOD_CONTRATAC`, `PROC_CONTRATACION` | Tipología |
| Nombre y RUN del inspector fiscal, datos del contratista | **Datos personales: no se usan ni se almacenan** |

### Resultado en la Región de Coquimbo (obras registradas desde 2015 hasta diciembre de 2026)

| Comuna | Obras | Término anticipado | Paralizada | Con recepción | Monto contratado ($ MM) |
| --- | --- | --- | --- | --- | --- |
| Ovalle | 696 | 4 | 0 | 19 | 207.590 |
| Coquimbo | 399 | 6 | 0 | 62 | 158.293 |
| La Serena | 376 | 7 | 0 | 25 | 210.161 |
| Vicuña | 199 | 0 | 0 | 2 | 71.376 |
| Combarbalá | 194 | 1 | 0 | 7 | 77.908 |
| Monte Patria | 175 | 3 | 0 | 6 | 106.693 |
| Illapel | 137 | 4 | 1 | 10 | 175.019 |
| Canela | 120 | 0 | 0 | 4 | 77.286 |
| Río Hurtado | 118 | 2 | 0 | 17 | 21.653 |
| La Higuera | 110 | 1 | 0 | 6 | 32.819 |
| Salamanca | 84 | 0 | 0 | 3 | 62.315 |
| Punitaqui | 66 | 0 | 0 | 2 | 83.557 |
| Andacollo | 64 | 0 | 0 | 2 | 24.679 |
| Paihuano | 57 | 0 | 0 | 0 | 15.192 |
| Los Vilos | 48 | 0 | 0 | 6 | 13.130 |
| **Total** | **2.843** | **28 (1,0 %)** | **1** | **171 (6 %)** | **≈ 1,34 billones** |

Nota: la comuna corresponde a la ubicación de la obra; contratante y mandante pueden ser servicios regionales.

**Otros hallazgos:**
- **59 %** de las obras (1.680) las contratan **municipalidades**. Los mayores mandantes son las municipalidades de Ovalle (456) y Coquimbo (200), el SERVIU (267), el GORE (166) y Vialidad (163).
- Los términos anticipados se concentran en **JUNJI (17 de 28)**, incluida la misma sala cuna y jardín infantil de Illapel terminada antes de tiempo **dos veces** (2017 y 2021). Le siguen la Municipalidad de Coquimbo (4), Arquitectura (3) y la Municipalidad de Río Hurtado (2).
- **Calidad de los datos:**
  - **2.311 de 2.843 obras (81 %) tienen avance físico en 0 %** y solo 376 están en 100 %;
  - solo **6 % registra recepción**;
  - la Contraloría pidió justamente actualizar el SISGEOB ([consolidado N°17](https://www.cnnchile.com/pais/contraloria-obras-publicas-inconclusas-recontratacion-sobrecosto-cgr/)).
- **Uniones posibles:** 2.354 obras (83 %) tienen un código de Mercado Público con formato válido y 997 (35 %) un código BIP válido.
- 346 obras (12 %) tienen un monto vigente mayor al contratado, es decir, modificaciones con aumento.
- **No hay historia temporal:** la API entrega el estado **actual**, no instantáneas por trimestre. Para análisis de supervivencia hay que construir la historia: fechas de inicio y término, más capturas periódicas desde ahora.

**Escala nacional (consolidado N°17 de la Contraloría):** 166.786 obras, 812 términos anticipados y 517 paralizadas sin recontratar. La proporción de positivos es baja (cerca de 0,5 a 1 %), pero son **más de 800 casos positivos**, suficientes para entrenar con técnicas para clases desbalanceadas.

### Condiciones de uso de GEO-CGR (restricción clave)

[Condiciones de uso](https://www.contraloria.cl/opencgrapp/geocgr/condiciones), punto 1.e: los datos se pueden descargar, copiar o imprimir **"solo para fines personales o institucionales, estando estrictamente prohibida su utilización para fines comerciales"**. Además, la Contraloría no garantiza la exactitud de los datos (1.b y 1.c).

## 4. Implicancias

### Para la tesis (viable)

- **Etiquetas:** GEO-CGR (término anticipado y paralización), con uso académico citado.
- **Variables:** OCDS (CC0), más el BIP y el SINIM.
- **Unión** mediante el código de Mercado Público (83 % en la región) y el código BIP.
- **Ajustes de diseño:**
  1. **H6** se plantea primero como **clasificación al momento de la adjudicación** ("¿terminará antes de tiempo?"), con validación temporal por año de adjudicación. El horizonte trimestral se aproxima con las fechas de inicio y término, más capturas periódicas desde ahora.
  2. Agregar un resultado descriptivo: la **brecha de actualización del registro** (81 % sin avance físico). Esto **fundamenta H7**: la evidencia de terreno llena un vacío medible del registro oficial.
  3. Usar técnicas para clases desbalanceadas y métricas apropiadas (AUC-PR, *recall* en el primer decil de riesgo).
  4. Excluir todos los datos personales (Ley 19.628 y, desde su vigencia, Ley 21.719).
- Conviene **declarar el uso en la tesis** y, si es posible, pedir una autorización formal a la Contraloría para uso académico. Esa solicitud sería a la Contraloría, no al GORE ni a los municipios.

### Para el emprendimiento (requiere ajuste)

**No se puede construir el producto comercial sobre los datos de GEO-CGR.** Alternativas:

| Alternativa | Detalle |
| --- | --- |
| **Datos del propio cliente** | El GORE o el municipio es dueño de lo que registra en el SISGEOB y de sus contratos. El producto los procesa con su autorización |
| **OCDS (CC0)** | Uso comercial permitido para variables y para la línea base nacional |
| **Etiquetas propias desde documentos públicos de Mercado Público** | Extracción con IA de resoluciones de término anticipado y modificaciones. Hay que verificar la licencia de los adjuntos |
| **Convenio con la Contraloría** | Como colaborador para mejorar la calidad del SISGEOB (alineado con su pedido de actualizar los registros) |
| **Separación de modelos** | El modelo de la tesis (entrenado con GEO-CGR) queda académico; el comercial se reentrena con datos CC0 y del cliente |

### Para la venta internacional

- **Perú:** INFOBRAS publica datos de obras. Hay que revisar su licencia de uso comercial.
- **Brasil:** el panel del TCU y obrasgov; ídem.
- **Colombia:** SECOP en OCDS, donde la ejecución se publica más que en Chile (VigIA la usó).
- **Regla general:** en cada país, revisar la **licencia** antes de diseñar el modelo comercial.

## 5. Nuevo argumento de producto, desde los datos

> En la Región de Coquimbo, **8 de cada 10 obras registradas en el sistema oficial no muestran avance físico actualizado** y solo 6 % registra recepción. El problema no es solo predecir, sino **saber en qué estado están hoy**.

Esto refuerza la combinación: modelo de riesgo (OCDS) + **Ficha del Vecino como registro de avance en terreno** + sincronización con el registro oficial. El último punto ayuda a las entidades a cumplir con la Contraloría, **sin culpas y con menos trabajo**.

## 6. Pendientes

- Revisar si la API de GEO-CGR expone la **fecha** del término anticipado (el campo trae un identificador).
- Revisar la licencia de los documentos adjuntos de Mercado Público.
- Evaluar una solicitud de autorización académica a la Contraloría.
- Revisar la licencia y cobertura de INFOBRAS (Perú) y SECOP (Colombia) para H8.
