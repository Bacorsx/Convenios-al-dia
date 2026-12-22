# Informes de Contraloría, datos en Chile, qué IA usar y verificaciones automáticas

Fecha: 16 de diciembre de 2026. Continúa [censo-sinim-y-prevencion-de-observaciones.md](censo-sinim-y-prevencion-de-observaciones.md).

Cuatro preguntas:

1. ¿Qué dicen los informes finales de Contraloría en la Región de Coquimbo?
2. ¿Cómo cumplir con que **toda la documentación y la revisión queden en Chile**?
3. ¿La IA debe ser **de pago** o **entrenada desde cero**?
4. ¿Cómo se revisa lo demás, **además de la revisión manual y las alertas**?

---

## 1. Informes de Contraloría en la región

### Fuente

- Portal de la Contraloría, sección "Últimas auditorías por sector y región", en [contraloria.cl](https://www.contraloria.cl/web/cgr/ultimas-auditorias-por-sector-y-region).
- Se revisaron **Región de Coquimbo → Municipios y Corporaciones** y **Gobierno Regional**, leídos en pantalla el 16-12-2026.
- Los informes solo se entregan como **descarga en PDF**. **No se descargó ninguno** (queda pendiente la autorización). El contenido viene de los títulos y de la prensa.

### Municipios y corporaciones (últimos 10 publicados)

| N° | Fecha | Entidad | Tema | Relación con "Convenios al día" |
| --- | --- | --- | --- | --- |
| 622/2026 | 07-10-2026 | Salamanca | Financiamiento de un club de fútbol | **Alta**: transferencia a un privado. La prensa reporta **cerca de $366 millones observados** y que la corporación municipal no tenía atribuciones para crear el club ([Al Aire Libre](https://www.alairelibre.cl/futbol/contraloria-exige-disolver-brujas-de-salamanca-gastos-irregulares-ascenso-primera-b/)) |
| 620/2026 | 06-10-2026 | Illapel | Recursos para un equipo profesional de básquetbol | **Alta**: mismo patrón, fondos municipales hacia un privado |
| 630/2026 | 02-10-2026 | Monte Patria | Pagos de honorarios y horas extra (gestión y salud) | Media: los honorarios y las horas extra suelen rendirse en convenios de salud |
| 428/2026 | 25-09-2026 | Combarbalá | Inspección de obra: mejoramiento de parque urbano | **Alta** si la obra la financia un convenio. Evidencia de avance físico |
| 563/2026 | 23-09-2026 | La Higuera | Causas judiciales de empresas de *factoring* | Media: muestra estrés de pagos. Las facturas cedidas cambian a quién se paga |
| 629/2026 | 06-10-2026 | Ovalle | Recuperación de licencias médicas | Baja |
| 676/2026 | 02-10-2026 | Los Vilos | Permisos de construcción | Baja |
| 864/2024 | seguimiento 17-08-2026 | Paihuano | Permisos de circulación | Baja |
| 589/2025 | seguimiento 06-08-2026 | Corporación Municipal Gabriel González Videla (La Serena) | Seguimiento de observaciones | Media: corporación municipal, receptor privado |
| 654/2023 | seguimiento 05-08-2026 | Coquimbo | Permisos de edificación | Baja |

### Gobierno Regional de Coquimbo (el principal otorgante de FRIL y FNDR)

| N° | Fecha | Tema | Relación |
| --- | --- | --- | --- |
| **968/2024** | 10-07-2025, seguimiento 19-08-2026 | **Gastos, estado de las transferencias** y uso de recursos, enero–septiembre de 2024 | **Muy alta**: es la mirada del otorgante sobre las transferencias. Es el más importante de leer |
| **743/2023** | 14-01-2025, seguimiento 18-05-2026 | Recursos **transferidos sin concurso a entidades privadas** | Alta: el patrón de los "convenios" de 2023 |
| 491/2022 | 30-09-2022 | Proyectos de **asignación directa del 6% del FNDR** | Alta: en esos proyectos los municipios y organizaciones son ejecutores |
| 887/2024 | 31-12-2024 | Gastos de funcionamiento (subtítulo 22) | Baja |
| 644/2026 | 25-09-2026 | Licencias médicas | Baja |

### Otro caso de la región: Seremi de las Culturas (Informe 580/2025)

Según la prensa ([El Desconcierto](https://eldesconcierto.cl/2025/12/15/contraloria-detecta-irregularidades-millonarias-en-la-seremi-de-las-culturas-de-coquimbo-y-ordena-sumario); [Diario Estrategia](https://www.diarioestrategia.cl/texto-diario/mostrar/5705836/cgr-detecta-fallas-control-dineros-no-rendidos-cuentas-seremi-cultura-coquimbo)):

- **Rendiciones aprobadas pero no contabilizadas** por $2.418 millones.
- **Rendiciones vencidas** por montos que la prensa informa distinto ($278 millones o $2.697 millones, según el medio). Falta verificarlo en el informe.
- Se ordenó un sumario y el caso se envió a la Fiscalía y al Consejo de Defensa del Estado.

### Qué aporta a la taxonomía de observaciones

1. **T11 (receptor privado intermedio)** aparece una y otra vez: clubes, corporaciones y entidades sin concurso. Es el riesgo más visible en la región.
2. **Tipo nuevo, T12: rendición aprobada que no está en la contabilidad.** La rendición se aprueba, pero la contabilidad no la registra. El sistema debe **cruzar el estado de la rendición con el registro contable**.
3. **Tipo nuevo, T13: pagos y cesión de facturas.** Cuando una factura se cede (*factoring*), el pago correcto es a quien la compró. Un error aquí genera juicios y respaldos que no calzan.
4. **Inspecciones de obra (T9):** para obras, la Contraloría verifica en terreno. La evidencia de avance (fotos con fecha y lugar, actas de recepción) es clave.

**Advertencia "sin culpas":** estos informes se usan para **aprender qué tipo de fallas ocurren**, no para señalar personas ni municipios. En la tesis y en las demos se citan por número y tema, sin nombres de funcionarios.

---

## 2. Toda la documentación y la revisión quedan en Chile

### Qué exige la ley (verificado)

| Norma | ¿Obliga a guardar datos en Chile? | Qué sí exige |
| --- | --- | --- |
| [DS 7/2023 SEGPRES, norma técnica de seguridad (Ley 21.180)](https://www.bcn.cl/leychile/navegar?idNorma=1195120) | **No.** Revisado el texto: no habla de ubicación | Política de seguridad, gestión de riesgos, registro de eventos y **gestión de los proveedores de nube** como categoría (art. 7) |
| Ley 21.719 de datos personales (rige desde el 15-10-2027) | **No**, pero regula las **transferencias internacionales** de datos personales | Si los datos salen de Chile, se requieren garantías. Guardarlos en Chile **evita ese régimen** |
| Res. CGR 2/2026 | No habla de ubicación | Autenticidad, integridad y firma electrónica avanzada (arts. 10–12); documentación disponible para la Contraloría (art. 30) |

**Conclusión:** la ley no obliga a guardar todo en Chile. **Igual se adopta como requisito del producto**, porque:

- es más estricto que la ley, así que la cumple siempre;
- simplifica la Ley 21.719 al no haber transferencias internacionales;
- es un argumento de venta frente a municipios y a la Contraloría;
- es coherente con la soberanía de datos públicos.

**Ojo:** no hay que decir que "la ley lo exige". Hay que decir que es **una decisión de diseño más estricta que la ley**.

### Qué significa "todo en Chile" en la práctica

| Elemento | Regla |
| --- | --- |
| Documentos, base de datos, respaldos | En centros de datos **ubicados en Chile**, con respaldo en un **segundo sitio también en Chile** |
| Revisión de la IA (inferencia) | El modelo corre **en Chile**. **Ningún documento ni texto de convenio sale a una API extranjera** |
| Claves de cifrado | Administradas en Chile (servicio de claves de la misma región, o en las instalaciones del municipio) |
| Registros de auditoría (*logs*) | En Chile, sin enviar a servicios de monitoreo extranjeros |
| Alertas | Correo del propio municipio o un servidor en Chile. **No** mandar contenido de documentos por WhatsApp ni por servicios extranjeros: solo un aviso del tipo "tienes 3 vencimientos" |
| Soporte técnico | Acceso solo desde Chile, con registro de cada acceso |
| Proveedores | Contrato que fije la ubicación en Chile y la lista de subcontratistas |
| Municipio que no quiere nube | **Opción local**: un servidor en el municipio con todo instalado |

### Dónde alojarlo (estado a diciembre de 2026)

| Opción | Estado | Comentario |
| --- | --- | --- |
| **AWS, región Chile (sa-west-1)** | Disponible desde el 09-12-2026 ([BNamericas](https://www.bnamericas.com/en/news/a-month-after-inauguration-aws-opens-chile-cloud-region-to-clients)) | Servicios base ya disponibles. **Bedrock (IA) aún no está en Chile**; se anunció para el primer año |
| **Google Cloud Santiago (southamerica-west1)** | Disponible desde 2021 | Sirve para cómputo y almacenamiento. Según la [documentación de residencia de Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency), **Gemini no procesa en Santiago**: la opción sudamericana es São Paulo |
| **Azure Chile Central** | Disponible desde 2025 | Las listas de modelos de Azure Foundry **no muestran Chile Central** ([Microsoft Learn](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)) |
| Centros de datos locales y servidor municipal | Disponible | Opción para quien no quiere nube pública |

**Hallazgo clave:** a diciembre de 2026, **ninguno de los grandes servicios de IA de pago procesa en Chile**. Si se usara uno, los convenios saldrían a Brasil o a Estados Unidos. Por eso la IA debe correr en servidores propios en Chile.

---

## 3. ¿IA de pago o entrenada desde cero?

### Las opciones

| Opción | Qué es | ¿Datos en Chile? | Costo | Calidad para esta tarea | Veredicto |
| --- | --- | --- | --- | --- | --- |
| **A. API de pago** (Claude, GPT, Gemini) | Se envía el texto a un proveedor | **No, hoy** (se procesa fuera) | Pago por uso; bajo al inicio | La más alta | **Descartada mientras no procese en Chile.** Se revisa cuando Bedrock u otro servicio llegue a Chile |
| **B. LLM entrenado desde cero** | Crear un modelo de lenguaje propio | Sí | **Prohibitivo**: miles de GPU y billones de palabras | Peor que los modelos abiertos | **Descartada.** No es viable ni necesaria |
| **C. Modelo abierto en servidores en Chile** | Descargar un modelo con pesos abiertos y correrlo en Chile | **Sí** | Costo fijo de GPU (nube en Chile o servidor propio) | Buena para extraer y clasificar con formato fijo | **Recomendada para la IA de lenguaje** |
| **D. Modelos pequeños entrenados desde cero** | Modelos clásicos de ML con los datos propios | **Sí** | Muy bajo; corre en un computador normal | Mejor que un LLM para datos en tabla | **Recomendada para el ML (H15) y las reglas** |

### Recomendación: arquitectura híbrida

```
                   ┌────────────────────────────────────────────┐
 Convenio, factura │ 1. Reglas deterministas (T1–T8, T12, T13)  │  sin IA, auditables
 informe, foto ──▶ │ 2. Modelo abierto en Chile (opción C)      │  extraer, clasificar, redactar
                   │ 3. Modelos ML propios (opción D)           │  riesgo H15, anomalías
                   └────────────────────────────────────────────┘
                          ▲ "adaptador de IA" intercambiable
                          └─ API de pago solo si procesa en Chile y el contrato lo permite
```

**1. Modelo abierto en Chile (para H1: extraer convenios y clasificar observaciones)**

- **Candidatos:**
  - **Latam-GPT** ([Hugging Face](https://huggingface.co/latam-gpt/Llama-3.1-70B-LatamGPT-SFT-1.0)): chileno, licencia Apache 2.0, 70 mil millones de parámetros. Una evaluación independiente previa lo deja **por debajo** de modelos abiertos más nuevos y más chicos en español ([vgaraujov](https://vgaraujov.github.io/posts/2026/blog-latamgpt-benchmarks/)). Además, 70B exige GPU grandes.
  - **Modelos abiertos medianos** (familias Qwen, Gemma o Llama, de 8 a 32 mil millones de parámetros): corren en una sola GPU. Según esa misma evaluación, rinden mejor en español.
- **Cómo usarlo:**
  - salida con **formato JSON fijo** (los 10 campos del art. 26);
  - **ajuste fino liviano (LoRA)** con convenios públicos etiquetados a mano;
  - siempre con **una persona que confirma**.
- **En la tesis:** se comparan 2 o 3 modelos abiertos con la misma prueba. La elección queda justificada con datos y no con preferencia. Latam-GPT entra como candidato por su valor local, no como opción garantizada.
- **Licencias:** revisar la licencia de cada modelo antes de usarlo en un producto comercial. No todas son iguales.

**2. Modelos propios "desde cero", pero pequeños (para H15 y las anomalías)**

- **H15 (riesgo de observación):** se entrena desde cero con INFOSISREC + Censo + SINIM. Se usan árboles de decisión potenciados (*gradient boosting*), con una regresión logística como base de comparación. Ese tipo de modelo **es el correcto** para datos en tabla, y entrenarlo desde cero es barato.
- **Detección de anomalías:** montos atípicos, compras fraccionadas y duplicados.
- **Lectura de documentos (OCR):** herramientas abiertas que corren en Chile, como Tesseract o PaddleOCR.

**3. Adaptador intercambiable.** El producto no depende de un proveedor. Si en 2027 llega a Chile un servicio de IA de pago, se puede activar por configuración y medir si mejora. Mientras tanto, todo funciona con lo que corre en Chile.

**Para la tesis**, todo corre **en el computador del estudiante en Chile**: modelo abierto local, ML local y datos públicos. Cumple "todo en Chile" sin costo de nube.

---

## 4. Cómo se revisa lo demás: verificaciones automáticas

Además de la revisión manual y las alertas por vencimiento, el sistema puede **cruzar automáticamente** cada rendición con fuentes y técnicas independientes. Así, la persona no revisa todo: revisa lo que el sistema marca.

### 4.1 Cruces con fuentes oficiales chilenas (los datos no salen de Chile)

| Verificación | Fuente | Qué detecta | Tipo |
| --- | --- | --- | --- |
| La factura existe, está vigente y no fue anulada | SII, verificación de documentos electrónicos | Facturas falsas o anuladas (T4) | Conector opcional |
| ¿La factura fue cedida? (*factoring*) | SII, registro de cesión de facturas | Pago al acreedor equivocado (T13) | Conector opcional |
| Situación tributaria del proveedor | SII, consulta de terceros | Proveedor sin actividad o sin inicio de actividades | Conector opcional |
| La orden de compra existe y calza con la factura | Mercado Público (API y datos abiertos OCDS) | Montos o proveedores que no coinciden; compra sin proceso | Conector opcional |
| Receptor privado inscrito | Registro de la Ley 19.862 (registros.gob.cl) | Transferencia a un privado no inscrito (T11; art. 24 n° 8) | Conector opcional |
| La firma electrónica avanzada es válida | Certificado de un prestador acreditado | Firma vencida o no avanzada (T5) | Automático |
| Proyecto con recomendación técnica (obras) | Banco Integrado de Proyectos, Ministerio de Desarrollo Social | Obra sin RS o con un costo distinto | Conector opcional |
| Estado público de la rendición | INFOSISREC | Diferencias entre el estado interno y el público | Lectura periódica |

En N0 (papel) y N1 (planillas), estos cruces se hacen **a pedido**: el usuario ingresa folio y RUT, y el sistema consulta. Así no se necesita integración.

### 4.2 Cuadraturas internas

| Verificación | Qué detecta |
| --- | --- |
| **Cartola bancaria vs egresos rendidos** | Pagos que no salieron del banco o que salieron y no se rindieron (T6) |
| **Rendición aprobada vs registro contable** | Lo del caso Seremi de las Culturas: aprobadas que no están en la contabilidad (T12) |
| **Saldo mes a mes** (recibido − invertido = saldo del mes siguiente) | Errores de arrastre (T6) |
| **Ítem vs presupuesto del convenio** | Sobregiro por ítem sin modificación aprobada (T3) |

### 4.3 Análisis de la evidencia

| Verificación | Qué detecta |
| --- | --- |
| **Metadatos de fotos** (fecha y GPS) vs lugar y plazo de la obra | Fotos de otra obra o de otra fecha (T9) |
| **Fotos repetidas** (huella de imagen) entre rendiciones o meses | La misma foto usada dos veces |
| **Metadatos del PDF** (fechas de creación y modificación, editor) | Documentos alterados después de firmados (T4) |
| **Documentos duplicados** (RUT emisor + folio + monto) entre convenios | Doble rendición (T8) |

### 4.4 Análisis estadístico (ML propio)

| Verificación | Qué detecta |
| --- | --- |
| **Montos atípicos** frente a proyectos similares (mismo fondo y tipo de obra) | Sobreprecios o errores de digitación |
| **Compras fraccionadas** justo bajo los umbrales de licitación | Fraccionamiento |
| **Concentración de proveedores** por convenio o unidad | Dependencia o riesgo |
| **Riesgo H15** por convenio | Dónde mirar primero |

**Regla "sin culpas":** una alerta estadística **no es una acusación**. Se muestra como "revisar", con la explicación, y la decide una persona. Este módulo **no cruza** datos de funcionarios con proveedores (parentescos, patrimonio). Eso es trabajo de la Contraloría y tiene un riesgo alto para los datos personales.

### 4.5 Control interno con muestreo (en lugar de revisarlo todo)

- **Muestra por riesgo:** la Unidad de Control revisa todas las rendiciones en rojo, una parte de las amarillas y una pequeña muestra al azar de las verdes. Las verdes se revisan para comprobar que el sistema no se equivoca.
- **Cuatro ojos:** quien prepara la rendición no es quien la aprueba. El sistema lo exige por rol.
- **Medir al propio sistema:** cuántas observaciones reales tenían una alerta previa y cuántas no. Así se ajustan las reglas.
- Esto calza con el **control interno** de la Res. 2/2026 (arts. 7 y 43) y le da a la Unidad de Control una herramienta que hoy no tiene.

### 4.6 Resumen: capas de revisión

| Capa | Quién o qué | Cubre |
| --- | --- | --- |
| 1. Reglas deterministas | Sistema | T1–T8, T12, T13 |
| 2. Cruces con fuentes oficiales | Sistema + conectores | T4, T5, T11, T13 |
| 3. Análisis de la evidencia | Sistema | T8, T9 |
| 4. IA de lenguaje en Chile | Modelo abierto | T3, T9, T10, observaciones recibidas |
| 5. ML de riesgo y anomalías | Modelos propios | Prioridad y casos atípicos |
| 6. Revisión humana por muestreo | Unidad de Control | Todo lo marcado + muestra al azar |
| 7. Alertas de plazo | Sistema | T1 y la respuesta a observaciones |

---

## 5. Requisitos nuevos

| Código | Requisito |
| --- | --- |
| RD-1 | Toda la documentación, la base de datos, los respaldos, los registros y la inferencia de IA residen en Chile, con respaldo en un segundo sitio en Chile. |
| RD-2 | Ningún contenido de documentos se envía a servicios fuera de Chile (incluidas las alertas y el monitoreo). |
| RD-3 | Opción de instalación local en el municipio. **Modificado:** solo para municipios con centro de informática; ver [hallazgos-cgr-e-infraestructura-municipal.md](hallazgos-cgr-e-infraestructura-municipal.md). |
| RD-4 | Contrato y documentación que declaren la ubicación de los datos y los subcontratistas (DS 7/2023, gestión de proveedores de nube). |
| RIA-1 | Adaptador de IA intercambiable. Por defecto, un modelo abierto en Chile; una API de pago solo si procesa en Chile. |
| RIA-2 | Comparar al menos 2 modelos abiertos con la misma prueba antes de elegir. |
| RIA-3 | El modelo de riesgo y la detección de anomalías se entrenan con modelos propios sobre datos públicos. |
| RV-1 | Conectores opcionales: SII, Mercado Público, registro de la Ley 19.862, Banco Integrado de Proyectos e INFOSISREC. En N0 y N1, consulta a pedido. |
| RV-2 | Cuadraturas con la cartola bancaria y con la contabilidad (T6, T12). |
| RV-3 | Análisis de metadatos de fotos y PDF, y detección de duplicados. |
| RV-4 | Muestreo por riesgo para la Unidad de Control, con separación entre quien prepara y quien aprueba. |
| RV-5 | Medición de cuántas observaciones reales tenían una alerta previa. |

---

## 6. Pendientes

1. ~~**Leer los informes completos**~~ **Hecho** en [hallazgos-cgr-e-infraestructura-municipal.md](hallazgos-cgr-e-infraestructura-municipal.md). Informes leídos:
   - GORE 968/2024 y 743/2023;
   - Salamanca 622/2026;
   - Illapel 620/2026;
   - Combarbalá 428/2026.
   Con esto se contaría cuántas veces aparece cada tipo T1–T13.
2. Confirmar las condiciones de uso de los servicios del SII (verificación de documentos, cesiones) y si permiten consultas automatizadas.
3. Seguir cuándo llega **Bedrock a la región Chile** y si algún servicio de IA de pago procesa en Chile en 2027.
4. Revisar las **guías técnicas** del DS 7/2023 (art. 12) sobre proveedores de nube.
5. Revisar las licencias de los modelos abiertos candidatos.
