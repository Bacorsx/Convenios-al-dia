# IA, ML y análisis de KPI: especificación técnica de "Convenios al día"

Fecha: 16 de diciembre de 2026. Completa [nivel-ingenieria-tesis.md](../01-idea/nivel-ingenieria-tesis.md), que decía *qué* aporta la tesis a nivel de ingeniería. Este documento dice **cómo** se integran la IA, el ML, el análisis de KPI y los demás componentes analíticos: datos, modelos, evaluación, operación y gobernanza.

**Restricciones que se mantienen:**

- Todo se procesa y se guarda en Chile (RD-1..4).
- El municipio solo usa un navegador (RI-1..6).
- Siempre decide una persona.
- Enfoque "sin culpas".
- La tesis usa solo datos públicos, sintéticos o de entrevistas con consentimiento.

---

## 1. Mapa: dónde va cada componente inteligente

```
 CICLO DEL CONVENIO     1 INGRESAR      2 PLANIFICAR      3 PREPARAR        4 ENVIAR   5 RESPONDER       6 APRENDER
                       ─────────────   ─────────────    ──────────────    ────────   ──────────────    ────────────
 IA (lenguaje)          M1 Extracción                    M6 Pertinencia               M7 Clasificación  M9 Biblioteca
                        del convenio                     (T10) y evidencia            M8 Borrador con   → reglas nuevas
                        (OCR + LLM)                      de actividad (T9)            citas (RAG)
 ML (tabular)                           M2 Riesgo H15    M4 Anomalías
                                        M3 Tiempo hasta  M5 Similitud de
                                        rendición        textos e imágenes
 Reglas y cálculo       R1 Norma        R2 Motor de      R3 Reglas T1–T8,
                        aplicable       plazos           T13, T14, cruces
 Optimización                           O1 Cola de trabajo priorizada (pérdida esperada × urgencia)
 Analítica (KPI)        ───────────── K: indicadores del municipio, del producto, de los modelos y del impacto ─────────────
```

| Código | Componente | Tipo | Pantalla de la maqueta | Hipótesis |
| --- | --- | --- | --- | --- |
| M1 | Extracción de convenios (art. 26) | OCR + LLM con salida estructurada | 1 | **H1** |
| M2 | Riesgo de observación o atraso | Clasificación tabular | 2 | **H15** |
| M3 | Tiempo hasta rendir o aprobar | Análisis de supervivencia | 2 | H15b (secundaria) |
| M4 | Anomalías en gastos | No supervisado | 3 | H6 |
| M5 | Similitud de textos e imágenes (informes copiados, fotos repetidas) | Embeddings y huellas perceptuales | 3 y 4 | RV-6 |
| M6 | Pertinencia del gasto (T10) y evidencia de actividad (T9) | LLM como apoyo, con recuperación de cláusulas | 3 | H16 (nueva, exploratoria) |
| M7 | Clasificación de observaciones | Texto, con línea base y LLM | 4 | H17 |
| M8 | Borrador de respuesta con citas | RAG sobre la norma, el convenio y la biblioteca | 4 | Evaluación cualitativa |
| M9 | Biblioteca de observaciones a reglas nuevas | Minería de patrones + aprobación humana | 4 | — |
| O1 | Cola de trabajo priorizada | Optimización simple | 2 | — |
| R1–R3 | Reglas deterministas | Motor de reglas | 1–3 | Precisión y exhaustividad |

---

## 2. Datos: de dónde salen y cómo se preparan

### 2.1 Fuentes

| Fuente | Uso | Unidad | Licencia o estado |
| --- | --- | --- | --- |
| INFOSISREC (exportación) | Etiquetas y variables de M2 y M3 | Proyecto | ⚠️ Descarga pendiente de autorización; licencia por confirmar |
| Censo 2024, SINIM, tipología SUBDERE | Variables de contexto de M2 y M3 | Comuna y año | Públicos |
| Convenios publicados en transparencia activa | Corpus de M1 (etiquetado manual) | Documento | Públicos; anonimizar RUT y nombres |
| Res. CGR 2/2026, Res. 30/2015, dictámenes | Base de conocimiento de M8 y fuente de R1–R3 | Artículo | Públicos |
| Informes finales de Contraloría | Ejemplos de observaciones para M7 y M9 | Hallazgo | Públicos ("sin culpas") |
| OCDS de ChileCompra | Cruces (proveedor, orden de compra) para R3 y M4 | Compra | CC0 |
| **Expedientes sintéticos** | Evaluación de R3, M4, M5 y M6 con errores sembrados | Rendición | Generados para la tesis |
| Entrevistas (tarjeta T1–T14) | Prioridades y pesos de la cola O1 | Persona | Con consentimiento |

### 2.2 Línea de procesamiento

```
 Documento (PDF/foto) ─▶ OCR si es imagen ─▶ texto por página ─▶ M1 extracción ─▶ ficha validada por una persona
                                                                       │
 Exportación INFOSISREC ─▶ limpieza ─▶ unión con Censo/SINIM ─▶ tabla de variables por proyecto y fecha de corte ─▶ M2, M3
                                                                       │
 Gastos y evidencia ─▶ metadatos (fecha, GPS, huellas) ─▶ R3, M4, M5 ─▶ semáforo
```

**Reglas de calidad de datos:**

- Se valida el formato de RUT, fechas y montos.
- Se registra el origen de cada dato.
- Cada exportación se versiona con la fecha de descarga, para que los experimentos se puedan reproducir.

### 2.3 Variable objetivo de H15 (definición operacional)

"Observado" en INFOSISREC es un **monto**, no un estado. Se proponen dos etiquetas y se informan ambas:

- **Y1 (observación relevante):** monto observado / monto rendido ≥ 5%. El umbral se analiza con sensibilidad: 1%, 5% y 10%.
- **Y2 (atraso):** saldo por rendir mayor que cero después de la fecha máxima de rendición.

**Población de entrenamiento:** solo proyectos **cerrados o vencidos**. Las variables se toman **a la fecha de corte**, por ejemplo al firmar o al primer informe, para no usar información del futuro.

---

## 3. Especificación de cada modelo

### M1 · Extracción del convenio (H1)

- **Entrada:** texto por página (OCR con Tesseract o PaddleOCR si el documento es una imagen).
- **Salida:** JSON con un esquema fijo:
  - los 10 elementos del art. 26;
  - fechas, montos, otorgante, fondo e ítems financiables;
  - plazo de restitución;
  - **para cada campo:** el valor, la página de origen, el texto citado y un nivel de confianza.
- **Método, por etapas (cada una se compara con la anterior):**
  1. **Línea base:** reglas y expresiones regulares (fechas, montos, "plazo de", "restitu…").
  2. **LLM abierto sin ajuste:** instrucciones y ejemplos, con salida restringida al esquema (decodificación guiada por esquema JSON).
  3. **LLM con ajuste fino liviano (LoRA):** sobre 150 a 300 convenios etiquetados.
- **Lectura de documentos largos:** se divide por secciones, se recupera la sección pertinente para cada campo y se consolida.
- **Datos:**
  - 300 convenios públicos de distintos otorgantes, etiquetados con una guía escrita;
  - **el 20% lo etiquetan dos personas,** para medir su acuerdo con el **κ de Cohen** (la máxima exactitud alcanzable).
- **Métricas:**
  - exactitud por campo (valor exacto o normalizado);
  - F1 para listas, como los ítems financiables;
  - tasa de campos "Falta" bien detectados;
  - **calibración:** cuando el modelo dice 90% de confianza, ¿acierta el 90% de las veces?;
  - tiempo por documento sin GPU y con GPU;
  - todo separado por otorgante y por calidad del documento (digital o escaneado).
- **Criterio de aceptación propuesto:**
  - ≥ 90% de exactitud en los campos críticos (fechas, montos, plazos);
  - el resto se marca "Revisar" para una persona.

### M2 · Riesgo de observación o atraso (H15)

- **Variables (≈ 30):**
  - **del proyecto:** fondo, otorgante, monto (en logaritmo), duración, norma, mes de inicio, número de cuotas, tipo de gasto principal;
  - **del historial del receptor:** proyectos anteriores con el mismo otorgante, % observado histórico (calculado solo con proyectos **anteriores** a la fecha de corte), convenios simultáneos;
  - **de la comuna:** población, % rural, grupo SUBDERE, grupo Ley 21.180, dependencia del Fondo Común Municipal, ingreso por habitante, personal municipal.
- **Modelos:**
  1. Regla simple: "otorgante y comuna con historial observado".
  2. Regresión logística regularizada.
  3. Gradient boosting (LightGBM o XGBoost).
- **Validación temporal:**
  - se entrena con proyectos iniciados hasta el año *t* y se prueba con los de *t+1*;
  - se repite por bloques (por ejemplo, entrenar 2019–2022 y probar 2023, luego entrenar 2019–2023 y probar 2024);
  - **no se usa una división al azar**, para no sobrestimar el desempeño.
- **Métricas:**
  - AUC-ROC y AUC-PR, esta última porque la clase positiva es minoritaria;
  - **precisión en el 10% de mayor riesgo** (si se revisa ese 10%, ¿cuántos observados encuentra?);
  - **calibración:** curva de calibración y Brier score;
  - todo separado por norma (Res. 30 o Res. 2) y por año.
- **Explicabilidad:**
  - valores SHAP por convenio, que la pantalla 2 muestra como "motivos";
  - importancia global de variables para el análisis de la tesis.
- **Equidad:** comparar el desempeño entre comunas grandes y pequeñas. El modelo no debe castigar a una comuna por ser pequeña, sino ayudarla a priorizar.
  - Se informa la tasa de falsos positivos por grupo SUBDERE.
  - Si hay sesgo, se recalibra por grupo.
- **Riesgo de cambio de norma:** la Res. 2/2026 cambia los plazos. Se mide el desempeño en los proyectos con Res. 2 aparte y, si cae, se reentrena con más peso para esos datos.

### M3 · Tiempo hasta rendir o aprobar (supervivencia)

- **Por qué:** muchos proyectos siguen abiertos. Eso es "censura": todavía no se sabe cuándo terminarán. El análisis de supervivencia usa esos casos en vez de descartarlos.
- **Modelos:** curvas de Kaplan-Meier por fondo y grupo de comunas, y un modelo de Cox, o *random survival forest*, con las mismas variables de M2.
- **Uso:** probabilidad de que un convenio siga sin rendir a la fecha máxima, y la carga de trabajo esperada por mes, que alimenta el calendario.
- **Métrica:** índice de concordancia (C-index) y Brier score integrado.

### M4 · Anomalías en gastos (H6)

- **Variables por gasto:** monto relativo al ítem y al convenio, proveedor nuevo o recurrente, distancia entre la fecha de la factura y la del pago, gasto cerca del cierre, fraccionamiento de compras.
- **Modelos:** Isolation Forest, puntaje robusto con medianas por tipo de gasto y reglas de negocio como control.
- **Evaluación:** sobre expedientes sintéticos con **anomalías sembradas** (montos atípicos, facturas en fin de semana, montos justo bajo un umbral), midiendo la precisión y la exhaustividad de las alertas.
- **Salida:** alerta amarilla "revisar" con su motivo. Nunca bloquea.

### M5 · Similitud de textos e imágenes

- **Textos (informes de actividades):**
  - primero TF-IDF con similitud coseno;
  - después embeddings multilingües corriendo en Chile;
  - umbral calibrado (por ejemplo, ≥ 0,9) para marcar "muy parecido";
  - se compara **entre personas y entre meses**.
- **Imágenes:**
  - huella criptográfica para la misma foto exacta;
  - **huella perceptual** (pHash) para la misma foto recortada o con otra resolución;
  - revisión de metadatos: fecha y GPS fuera del período o del lugar de la obra.
- **Evaluación:** sobre pares sintéticos (copias, parafraseos, fotos recortadas), midiendo precisión y exhaustividad según el umbral.

### M6 · Pertinencia del gasto (T10) y evidencia de actividad (T9) (H16, exploratoria)

- **Qué hace:** con la cláusula de ítems financiables recuperada del convenio (M1), un LLM evalúa si cada glosa de gasto **parece** pertinente y explica por qué, citando la cláusula.
- **Límite:** es apoyo, no decisión. La salida es "probablemente pertinente", "dudoso" o "probablemente no pertinente", siempre con la cita.
- **Evaluación:** 200 glosas etiquetadas por dos personas (κ de Cohen); exactitud y, sobre todo, **exhaustividad de "dudoso"** (que no se escapen los no pertinentes).
- **Si no alcanza la calidad necesaria:** queda como trabajo futuro. La tesis lo informa como un resultado válido.

### M7 · Clasificación de observaciones (H17)

- **Clases:** T1–T14 y "Otro".
- **Modelos:**
  1. TF-IDF con regresión logística (línea base);
  2. LLM con instrucciones y ejemplos;
  3. LLM con ajuste fino, si hay datos suficientes.
- **Datos:** observaciones de los informes de Contraloría, ejemplos de las entrevistas y observaciones sintéticas redactadas por una persona y revisadas.
- **Métricas:** F1 macro y matriz de confusión. Interesa sobre todo **no confundir T9 con T4**, porque piden respaldos distintos.

### M8 · Borrador de respuesta con citas (RAG)

- **Cómo funciona:**
  - se recupera el artículo de la norma, la cláusula del convenio y las respuestas anteriores aprobadas de la biblioteca;
  - el LLM redacta un borrador **que cita sus fuentes** y una lista de documentos a adjuntar.
- **Protección contra invenciones:** cada afirmación debe tener una cita. Si no la hay, se marca "[Completar]".
- **Evaluación:**
  - fidelidad (qué parte de las afirmaciones está respaldada por la cita);
  - utilidad percibida, con una escala de 1 a 5 aplicada por 3 o 4 personas en la prueba de usabilidad;
  - tiempo para escribir la respuesta con y sin borrador.

### M9 · Biblioteca de observaciones → reglas nuevas

- **Cómo funciona:**
  - se agrupan las observaciones por otorgante, fondo, tipo y tipo de gasto;
  - si un patrón se repite (por ejemplo, 3 o más veces en 24 meses), se **propone** una regla preventiva;
  - una persona la aprueba.
- **Métrica:** número de reglas aprobadas y tasa de repetición del mismo tipo de observación después de aprobar la regla (KPI K-M6).

### O1 · Cola de trabajo priorizada

- **Puntaje de prioridad = pérdida esperada × urgencia:**
  - pérdida esperada = P(observación o atraso) de M2 × monto en riesgo;
  - urgencia = 1 / días hábiles hasta el vencimiento, con un mínimo.
- **Restricción:** horas disponibles del equipo, declaradas por el municipio. Se asignan tareas por orden de puntaje hasta agotar la capacidad (algoritmo voraz, tipo problema de la mochila).
- **Evaluación (simulación):** se compara contra "por fecha de vencimiento" y "por monto" en carteras sintéticas. Se mide el monto en riesgo cubierto y los vencimientos perdidos.

### R1–R3 · Reglas deterministas

- **Qué son:** reglas declarativas, como tablas de decisión versionadas, separadas del código. Por ejemplo: "si la fecha de la factura es anterior a la total tramitación, entonces T2 en rojo".
- **Parámetros:** plazos por norma y año.
- **Pruebas:**
  - pruebas unitarias por regla y casos límite (feriados, cambio de año, conviven Res. 30 y Res. 2);
  - **precisión y exhaustividad** sobre expedientes sintéticos con errores sembrados.

---

## 4. Sistema de KPI y análisis

### 4.1 Cuatro niveles de indicadores

| Nivel | Para quién | Pregunta que responde |
| --- | --- | --- |
| **K-M: gestión del municipio** | DAF, alcaldía, concejo | ¿Estamos rindiendo a tiempo y bien? |
| **K-P: producto** | Equipo del producto | ¿Lo usan y les sirve? |
| **K-ML: modelos** | Equipo técnico y tesis | ¿Los modelos siguen funcionando bien? |
| **K-I: impacto** | Comisión, otorgante, comprador | ¿Mejoró el resultado gracias a la herramienta? |

### 4.2 KPI de gestión del municipio (K-M)

| Código | Indicador | Fórmula | Fuente | Frecuencia | Meta (a validar) |
| --- | --- | --- | --- | --- | --- |
| K-M1 | Informes mensuales a tiempo | Informes presentados dentro de plazo / informes exigibles | Calendario | Mensual | ≥ 95% |
| K-M2 | Tasa de observación | Monto observado / monto rendido | Registro de observaciones; INFOSISREC | Trimestral | Bajar 30% respecto de la línea base |
| K-M3 | Días para responder una observación | Mediana de días hábiles entre la recepción y la respuesta | Pantalla 4 | Mensual | < 50% del plazo legal |
| K-M4 | Monto restituido | Suma restituida / monto transferido | INFOSISREC | Semestral | Bajar |
| K-M5 | Antigüedad de lo pendiente | Monto por rendir en tramos (≤ 30, 31–90, > 90 días) | Pantalla 2 | Semanal | Nada en > 90 días |
| K-M6 | Observaciones repetidas | Observaciones del mismo tipo y otorgante ya vistas antes / total | Biblioteca | Semestral | Bajar |
| K-M7 | **Índice de gestión de convenios (IGC)** | Promedio ponderado normalizado de K-M1 a K-M5 (0 a 100) | Calculado | Trimestral | Comparable entre comunas del mismo grupo SUBDERE |

**El IGC** se inspira en índices de gestión como el de proyectos de regalías de Colombia (ver [benchmark-internacional-cartera-royalty.md](../../FichaDelVecino/investigacion/benchmark-internacional-cartera-royalty.md)).

- **Cálculo de la línea base:** con datos públicos de INFOSISREC, para las 15 comunas, **antes** de cualquier piloto. Es un resultado de la tesis.
- **Pesos:** se definen con las entrevistas (análisis de decisión multicriterio, por ejemplo con comparación por pares) y se prueba su sensibilidad.
- **Cuidado "sin culpas":** el IGC compara **grupos de comunas similares**, no hace un ranking para castigar.

### 4.3 KPI del producto (K-P)

| Código | Indicador | Fórmula |
| --- | --- | --- |
| K-P1 | Cobertura | Convenios activos registrados / convenios activos en INFOSISREC |
| K-P2 | Uso activo | Usuarios con alguna acción en la semana / usuarios habilitados |
| K-P3 | Alertas atendidas | Alertas resueltas antes del vencimiento / alertas emitidas |
| K-P4 | **Valor preventivo** | Observaciones reales que tuvieron una alerta previa / observaciones reales |
| K-P5 | Corrección humana de la IA | Campos de M1 corregidos / campos extraídos (es la exactitud real en uso) |
| K-P6 | Tiempo ahorrado | Minutos por convenio para hacer la ficha y preparar la rendición, con y sin herramienta |
| K-P7 | Desempeño técnico | Tiempo de carga con conexión lenta; disponibilidad del servicio; tiempo de los lotes de IA |

### 4.4 KPI de los modelos (K-ML), para el monitoreo continuo

| Código | Indicador | Umbral de alerta |
| --- | --- | --- |
| K-ML1 | Exactitud de M1 en uso (desde K-P5) | Cae más de 5 puntos respecto de la evaluación |
| K-ML2 | AUC-PR y calibración de M2 con los casos cerrados del trimestre | Cae más de 10% |
| K-ML3 | **Deriva de datos:** cambio en la distribución de las variables (índice de estabilidad poblacional, PSI) | PSI > 0,2 |
| K-ML4 | Tasa de "Revisar" y de alertas descartadas por las personas | Aumenta sostenidamente (fatiga de alertas) |
| K-ML5 | Fidelidad de las citas de M8 (muestreo mensual) | < 95% |

### 4.5 Análisis de impacto (cómo se demuestra que la herramienta mejora el resultado)

Para la tesis, con datos públicos y simulación:

1. **Retrospectivo:** ¿M2 habría identificado a tiempo los proyectos que terminaron observados? Se mide con una validación temporal (sección 3).
2. **Simulación de la cola O1:** monto en riesgo cubierto con el mismo esfuerzo, comparado con las estrategias actuales.
3. **Experimento controlado con expedientes sintéticos:**
   - participantes con experiencia revisan expedientes con y sin la herramienta, en orden alternado;
   - se miden errores detectados, tiempo y falsos positivos;
   - diseño cruzado (*within-subjects*) y prueba estadística pareada, por ejemplo la de Wilcoxon.

Para un piloto futuro (fuera de la tesis):

4. **Diferencias en diferencias:** comparar K-M1, K-M2 y K-M3 de las comunas con la herramienta y de comunas similares sin ella (mismo grupo SUBDERE), antes y después.
5. **Serie de tiempo interrumpida** en la comuna piloto, controlando el cambio de norma de 2026–2027, que afecta a todas las comunas por igual.

### 4.6 Tablero (qué ve cada usuario)

| Usuario | Vista |
| --- | --- |
| DAF | Cola O1, vencimientos, K-M1, K-M3, K-M5 |
| Alcaldía y concejo | IGC, monto en riesgo, tendencia trimestral, sin detalle por funcionario |
| Unidad de Control | Alertas M4 y M5, muestreo por riesgo, K-M6 |
| Equipo técnico | K-P y K-ML, deriva, lotes de IA |
| Otorgante (2.ª etapa) | Antigüedad por receptor y K-M1 agregado, solo de lo ya enviado |

---

## 5. Operación de los modelos (MLOps) y la IA

| Tema | Decisión |
| --- | --- |
| **Versionado** | Datos (fecha de exportación), código, modelos y reglas con su versión. Cada predicción guarda qué versión la produjo |
| **Registro de experimentos** | MLflow o similar, en un servidor en Chile |
| **Persona en el circuito** | Cada corrección (ficha, clasificación, alerta descartada) se guarda como etiqueta nueva |
| **Reentrenamiento** | Trimestral, o cuando K-ML se sale de su umbral. Siempre se compara con el modelo vigente antes de reemplazarlo (prueba en sombra) |
| **Fichas de modelo** | Una ficha por modelo: propósito, datos, métricas por grupo, límites y usos no permitidos |
| **Inferencia** | Lotes en el servicio central. LLM servido con vLLM o llama.cpp; modelos tabulares en procesador común |
| **Retroceso** | Si un modelo falla, el sistema sigue funcionando solo con reglas (modo degradado) |
| **Costo** | Medir el costo por documento procesado y por municipio y mes (insumo de la evaluación económica) |

---

## 6. Gobernanza y ética de la IA

- **Usos no permitidos:**
  - evaluar o puntuar a funcionarios;
  - decidir la aprobación o el rechazo de rendiciones;
  - procesar datos de salud o listas de beneficiarios en el MVP.
- **Transparencia:** cada alerta dice si viene de una regla, de un modelo o de la IA de lenguaje, y por qué.
- **Datos personales (Ley 21.719, rige desde el 15-10-2027):**
  - minimización y anonimización de RUT y nombres antes de entrenar;
  - registro de las actividades de tratamiento;
  - evaluación de impacto si corresponde.
- **Seguridad de la IA:** los documentos subidos se tratan como **datos, no como instrucciones**, para que un PDF no pueda "dar órdenes" al LLM (inyección de instrucciones). Las salidas se validan contra el esquema.
- **Marco de referencia:** la Política Nacional de IA de Chile y el proyecto de ley de IA. *Hay que verificar su estado en diciembre de 2026.*

---

## 7. Tecnología propuesta (todo puede correr en Chile)

| Capa | Opción | Por qué |
| --- | --- | --- |
| Interfaz | HTML liviano con renderizado en servidor y poco JavaScript; módulo de captura sin conexión para el celular | Equipos de gama baja (RI-2) |
| Backend | Python con FastAPI | Mismo lenguaje que el ML |
| Base de datos | PostgreSQL con pgvector (embeddings) | Una sola base; búsqueda semántica sin un servicio extra |
| Documentos | Almacenamiento de objetos en Chile, cifrado | RD-1 |
| OCR | Tesseract o PaddleOCR | Abiertos, sin GPU |
| LLM | Modelo abierto de 7–30 mil millones de parámetros, cuantizado, servido con vLLM o llama.cpp; elegido con la evaluación de M1 | Datos en Chile; costo |
| ML tabular | scikit-learn, LightGBM, lifelines o scikit-survival, SHAP | Estándar, explicable |
| Tareas en lote | Cola de trabajos (por ejemplo, Celery o RQ) | IA en lotes (RI-5) |
| Experimentos | MLflow | Reproducibilidad |
| Tablero | Vistas de la propia aplicación; para el análisis de la tesis, Jupyter | Sin licencias |

**Para la tesis:** todo corre en el **portátil del estudiante** con datos públicos y sintéticos. El modelo de lenguaje es pequeño y cuantizado, así que no necesita GPU, aunque sí más tiempo. Es la misma prueba que valida RI-5.

---

## 8. Plan de experimentos de la tesis (resumen)

| # | Experimento | Datos | Comparación | Métrica principal |
| --- | --- | --- | --- | --- |
| E1 | Extracción de convenios (M1) | 300 convenios públicos etiquetados | Reglas, luego LLM, luego LLM con LoRA | Exactitud por campo y calibración |
| E2 | Riesgo (M2) | INFOSISREC + Censo + SINIM | Regla simple, luego logística, luego gradient boosting | AUC-PR y precisión en el 10% superior; resultados por grupo |
| E3 | Supervivencia (M3) | INFOSISREC | Kaplan-Meier, luego Cox o RSF | C-index |
| E4 | Reglas y anomalías (R3, M4, M5) | Expedientes sintéticos con errores sembrados | Sin herramienta, luego con herramienta | Precisión y exhaustividad |
| E5 | Clasificación de observaciones (M7) | Contraloría + sintéticas | TF-IDF, luego LLM | F1 macro |
| E6 | Cola priorizada (O1) | Carteras simuladas | Por fecha, por monto, por O1 | Monto en riesgo cubierto |
| E7 | Usabilidad y tiempo | Maqueta o prototipo con 4–6 personas | Con y sin herramienta | Tiempo, errores y escala SUS |
| E8 | Infraestructura débil | PC de gama baja y conexión lenta simulada | Contra las metas de RI-2 | Tiempo de carga y peso |
| E9 | Línea base del IGC | INFOSISREC de las 15 comunas | Por grupo SUBDERE | Descriptivo. **IGC-0 hecho:** [e9-igc/README.md](../05-experimentos/e9-igc/README.md) |

**Alcance realista:**

- **Núcleo obligatorio:** E1, E2, E4, E8 y E9.
- **Deseables:** E3, E5 y E6.
- **E7** depende del acceso a participantes.
- **M6 y M8** son exploratorios.

---

## 9. Pendientes

1. Autorizar la exportación de INFOSISREC: E2, E3 y E9 dependen de ella.
2. Recolectar y etiquetar los 300 convenios públicos (guía de etiquetado y segunda persona para el κ).
3. Elegir el modelo de lenguaje abierto con una prueba corta de E1 (licencia, español, tamaño).
4. Definir los pesos del IGC con las entrevistas.
5. Verificar el estado del proyecto de ley de IA en Chile.
6. Agregar a la maqueta la vista "Tablero de KPI" y la "cola priorizada".
