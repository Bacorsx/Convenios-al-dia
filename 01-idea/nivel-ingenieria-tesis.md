# Nivel de ingeniería de la tesis: qué la diferencia de una solución técnica

Fecha: 16 de diciembre de 2026. Compara "Convenios al día" con la propuesta anterior, "Ficha del Vecino" (v1–v3).

> **Detalle técnico:** la integración de IA, ML, KPI y MLOps está en [ia-ml-kpi-especificacion.md](../03-diseno/ia-ml-kpi-especificacion.md).
>
> **Advertencia:** esta es una comparación de criterios generales. Hay que contrastarla con el **perfil de egreso y la rúbrica de tesis de la carrera de ingeniería de INACAP**, que no se revisaron aquí. Es el pendiente 1 de la sección 6.

---

## 1. La diferencia en una frase

- **Nivel técnico:** construir bien una solución a un problema que ya está definido.
- **Nivel de ingeniería:** **definir el problema con evidencia**, elegir entre alternativas con restricciones reales (normativa, costo, infraestructura, riesgo) y **demostrar con mediciones** que la solución funciona mejor que lo que existe.

| Dimensión | Nivel técnico | Nivel de ingeniería |
| --- | --- | --- |
| **Problema** | Se asume: "hoy se usa Excel, hagamos una aplicación" | Se mide: cuánto dinero, cuántos casos, quién pierde y por qué |
| **Requisitos** | Funcionales: pantallas y formularios | Además, derivados de normas, restricciones medibles y requisitos no funcionales con metas |
| **Diseño** | Una solución | Alternativas comparadas, con su costo y riesgo, y una decisión justificada |
| **Núcleo** | Registrar, mostrar, notificar (CRUD y flujo) | Un problema no trivial: modelar, predecir, verificar, optimizar |
| **Validación** | "Funciona" (pruebas funcionales) | Hipótesis con métricas, comparadas contra una línea base |
| **Alcance** | Un cliente | Se puede generalizar: otros municipios, la región, el país |
| **Resultado** | Un sistema | Un sistema más conocimiento nuevo: hallazgos, modelos, método |

---

## 2. Ficha del Vecino frente a Convenios al día

**Ficha del Vecino** era un sistema para que los vecinos reporten problemas del barrio con una foto, un inspector los verifique en terreno y el caso se siga hasta su solución. Tenía un **buen diseño**:

- 27 procesos BPMN;
- estados formales;
- modelo de datos;
- prototipo de 27 pantallas.

Pero su **núcleo era digitalizar un flujo que ya existe** (reemplazar una planilla Excel por un sistema de casos). Es un trabajo técnico bien hecho, y es justo lo que la crítica destructiva cuestionó: el problema no tenía una cuantificación clara, ni un comprador con dolor medible, ni un componente que exigiera ingeniería.

| Dimensión | Ficha del Vecino | Convenios al día |
| --- | --- | --- |
| **Problema** | "Los reclamos se registran en Excel" (supuesto, sin cifra) | $543.167 millones transferidos y $127.924 millones por rendir en la región; 7,4% observado, con 16,3% en La Higuera; un otorgante que explica solo el 7–26% de sus saldos (INFOSISREC, IF 968/2024) |
| **Quién paga y por qué** | No estaba claro | Finanzas (DAF), que por ley rinde y sufre el bloqueo de fondos y la restitución (arts. 22, 38 y 44) |
| **Requisitos** | Pantallas y flujos | Derivados de la Res. 2/2026 artículo por artículo, de la Ley 21.719, de la infraestructura medida (UDP) y de los hallazgos de Contraloría: RO, RD, RIA, RV y RI |
| **Núcleo técnico** | Flujo de casos con evidencia fotográfica | Extracción con IA (H1), predicción de riesgo (H15), motor de reglas con plazos variables por año, verificación de evidencia y detección de anomalías |
| **Alternativas evaluadas** | Pocas | IA de pago, entrenada desde cero o abierta en Chile; instalación local o servicio central; operación por un proveedor, por el Gobierno Regional o propia |
| **Validación** | Revisión del diseño con el municipio | Hipótesis falsables con métricas (exactitud por campo, AUC contra una regla simple, precisión y exhaustividad de las reglas, metas de carga en equipos de gama baja) |
| **Generalización** | Una comuna | Muestra estratificada de 5 comunas; modelo entrenado con todos los proyectos públicos; diseño a escala nacional |
| **Conocimiento nuevo** | — | Taxonomía de observaciones T1–T14; comparación entre la mezcla de auditorías y la del día a día; modelo de riesgo |

**Ficha del Vecino no se pierde:** su trabajo de BPMN, estados y evidencia fotográfica sigue sirviendo como base metodológica. La diferencia es el **problema elegido**: este exige decisiones de ingeniería.

---

## 3. Los aportes de ingeniería de esta tesis (lo que hay que mostrar)

1. **Formalizar la norma como modelo.**
   - Los arts. 25, 26 y 36 y los transitorios se convierten en **reglas verificables**.
   - Ejemplo: un motor de plazos con parámetros por año (40, 30 y 20 días hábiles) y por norma (Res. 30 o Res. 2).
   - Es modelamiento: un texto legal ambiguo pasa a un modelo formal, con sus casos límite documentados.
2. **Construir una taxonomía propia (T1–T14).**
   - Sale de la norma, de 5 informes de Contraloría y de las entrevistas.
   - Para cada tipo se decide **cómo se detecta**: regla, cruce de datos, IA o revisión humana.
3. **Modelo predictivo con método (CRISP-DM).**
   - Se define la variable objetivo, se usan solo proyectos cerrados y se evita la fuga de información entre los datos de entrenamiento y de prueba.
   - Se compara contra una regla simple y contra regresión logística, y se separan los resultados por norma y por año.
4. **Diseño bajo restricciones reales, con trade-offs explícitos.**
   - Datos en Chile, cuando ninguna IA de pago procesa hoy en Chile.
   - Equipos municipales débiles.
   - Ley de datos personales.
   - Cada decisión se registra con sus alternativas descartadas (sección 5).
5. **Arquitectura justificada por costo.**
   - La IA se comparte en lotes en un servicio central en vez de una GPU por municipio.
   - Esto se puede **cuantificar** con el costo total por municipio y por tamaño de comuna.
6. **Evaluación del artefacto (Design Science Research).**
   - Requisitos, luego artefacto, luego evaluación con métricas, luego aprendizaje.
   - Experimentos reproducibles con datos públicos y expedientes sintéticos con errores sembrados.
7. **Requisitos no funcionales medidos, no declarados.**
   - Peso por página, tiempo de carga con una conexión lenta simulada, funcionamiento en un equipo de gama baja y tiempo de la IA sin GPU.

---

## 4. Qué falta para que el nivel de ingeniería sea indiscutible

| Brecha | Por qué importa | Qué hacer |
| --- | --- | --- |
| **Evaluación económica** | La ingeniería decide con costo y beneficio, no solo con funcionalidad | Costo total de propiedad por tamaño de comuna (servidor en Chile, GPU compartida, soporte), contra el costo evitado (restituciones, fondos bloqueados, horas). Calcular VAN o un punto de equilibrio con escenarios |
| **Cuantificar el problema por municipio** | Hoy hay cifras regionales; falta el costo por comuna | Monto reintegrado y rendiciones vencidas por municipio (INFOSISREC, pendiente de autorizar la descarga) |
| **Experimentos con línea base** | "Funciona" no basta; hay que probar que es mejor | H1 contra la lectura manual (tiempo y errores); H15 contra una regla simple; reglas contra una revisión sin herramienta, en expedientes sintéticos |
| **Registro de decisiones de arquitectura** | Muestra el razonamiento de ingeniería | Un documento corto por decisión: contexto, alternativas, decisión y consecuencias (ver sección 5) |
| **Trazabilidad** | Demuestra que todo requisito se diseñó y se probó | Una matriz que une cada artículo o hallazgo con su requisito, su componente y su prueba |
| **Análisis de sensibilidad y riesgo** | Muestra qué pasa si cambian los supuestos | Qué pasa si la IA acierta 70% y no 90%, si el Estado agrega funciones a SISREC o si sube el costo de la GPU |
| **Validación con usuarios** | Hay que confirmar que el problema es real para quien lo vive | 8 a 12 entrevistas con la tarjeta T1–T14 y una prueba de usabilidad de la maqueta |
| **Calidad y seguridad del software** | Es una exigencia de ingeniería de software | Pruebas automatizadas del motor de reglas, modelo de amenazas y registro de auditoría |

---

## 5. Decisiones de arquitectura ya tomadas (para documentar)

| # | Decisión | Alternativas descartadas | Motivo principal |
| --- | --- | --- | --- |
| D1 | Copiloto **antes** de SISREC, sin enviar a SISREC | Reemplazar SISREC; integrarse para enviar automáticamente | SISREC es obligatorio; la firma y la responsabilidad son de una persona |
| D2 | Reglas para lo seguro, IA para lo que hay que interpretar | IA en todo; solo reglas | Hay que poder auditar y explicar; T9 y T10 necesitan interpretar texto |
| D3 | Modelo abierto corriendo en Chile, con un adaptador intercambiable | IA de pago; modelo entrenado desde cero | Datos en Chile; costo; ningún proveedor grande procesa hoy en Chile |
| D4 | Servicio central compartido; el municipio solo usa un navegador | Servidor en cada municipio | No hay infraestructura ni personal de informática en las comunas rurales |
| D5 | IA en lotes, no en tiempo real | Respuesta inmediata | Compartir una GPU entre muchos municipios baja el costo |
| D6 | Plazos parametrizados por norma y año | Plazos fijos en el código | Gradualidad 2027–2029; conviven la Res. 30 y la Res. 2 |
| D7 | Riesgo explicable (con motivos) y enfoque "sin culpas" | Puntaje sin explicación | Que lo acepten los funcionarios; evitar que se vea como fiscalización |

---

## 6. Cómo decirlo en la defensa

> "Ficha del Vecino digitalizaba un flujo. Esta tesis parte de un problema medido: cientos de miles de millones por rendir y una tasa de observación que llega a 16% en las comunas pequeñas. Convierte una norma nueva en un modelo verificable y diseña bajo restricciones reales: datos en Chile, equipos débiles y una ley de datos personales. Además, demuestra con métricas, frente a una línea base, que la extracción, la predicción y las reglas reducen el riesgo de observación. Eso es ingeniería: decidir con evidencia, con costos y con pruebas."

**Pendientes:**

1. Revisar el perfil de egreso y la rúbrica de tesis de la carrera de ingeniería de INACAP, y ajustar esta comparación.
2. Agregar la evaluación económica y la matriz de trazabilidad al plan de la tesis.
