# "Convenios al día": de qué trata, qué abarca, qué considera y cómo explicarlo

Fecha: 16 de diciembre de 2026. Consolida la investigación hasta hoy en un solo documento, para explicar la solución antes de seguir analizando el problema.

> **Nombre de trabajo:** "Convenios al día". El repositorio se llama "Ficha del Vecino" por la idea original.
>
> **Decisión (16-12-2026):** se mantiene el nombre del repositorio para no romper referencias internas. La documentación de la versión 4 va separada de los archivos v1–v3 (`index.html`, diagramas, README), en una rama o carpeta propia, cuando termine la planificación. El cambio de nombre se decide **cuando se congele el prototipo de tesis**.

---

## 1. La idea en una frase

**Un copiloto para que los municipios cumplan sus convenios de transferencia y rindan a tiempo, completos y sin observaciones, antes de subir la rendición a SISREC.**

## 2. Pitch

### Versión de 30 segundos

> Los municipios chilenos ejecutan cientos de miles de millones de pesos que les transfieren el Gobierno Regional, SUBDERE y los ministerios. Cada convenio obliga a rendir cuentas todos los meses, incluso cuando no hay gasto. Si un municipio se atrasa, deja de recibir fondos nuevos, y lo observado se devuelve. Hoy esto se controla con planillas Excel, y quien más sufre es el municipio pequeño, con poca gente.
> **Convenios al día** lee cada convenio con IA, arma el calendario de obligaciones, revisa la rendición antes de enviarla y ayuda a responder las observaciones. Funciona con un navegador común, incluso en municipios que trabajan en papel, y todos los datos quedan en Chile.

### Versión de 2 minutos (estructura)

1. **Problema:** muchas obligaciones, poca gente, consecuencias graves (bloqueo de fondos y restitución).
2. **Por qué ahora:** la **Res. CGR 2/2026** rige desde el 01-07-2026. Exige informes mensuales y plazos más cortos que se aplican en forma gradual. SISREC es obligatorio.
3. **Solución:** los 6 pasos del ciclo de vida del convenio (sección 5).
4. **Por qué funciona:** reglas basadas en la propia norma, evidencia exigida por tipo de gasto, IA que lee convenios y un modelo que predice el riesgo de observación.
5. **Para quién:** Finanzas (DAF), que es quien rinde por ley, más SECPLAN y la Unidad de Control.
6. **Diferencia:** SISREC recibe la rendición, el ERP lleva la contabilidad y Excel no avisa. **Nadie ayuda al municipio a prepararse.**
7. **Evidencia:** datos de INFOSISREC, Censo, SINIM e informes de Contraloría de la región (sección 11).
8. **Pedido:** depende de a quién se presenta. Comité de tesis: aprobar el alcance. Municipio, más adelante: una prueba piloto.

### Frases útiles para explicarlo

- **Analogía:** "Es como el asistente de una declaración de impuestos, pero para los convenios: te dice qué falta, qué vence y qué está mal antes de enviar."
- **Lo que no es:** "No reemplaza SISREC ni al ERP: prepara lo que después se sube."
- **Enfoque "sin culpas":** "No busca culpables. Ayuda a que las cosas lleguen bien a la primera."

---

## 3. El problema, con datos

| Dato | Valor | Fuente |
| --- | --- | --- |
| Transferido a ejecutores de la Región de Coquimbo (2023–2026) | **$543.167 millones**, en 7.205 proyectos | INFOSISREC ([infosisrec-region-coquimbo.md](../02-normativa-y-datos/infosisrec-region-coquimbo.md)) |
| Por rendir en la región | **$127.924 millones** | INFOSISREC |
| Monto observado sobre lo rendido | 7,4% en la región; **16,3% en La Higuera, 12,8% en Río Hurtado** | INFOSISREC ([segmentacion-comunas-region-coquimbo.md](../02-normativa-y-datos/segmentacion-comunas-region-coquimbo.md)) |
| Las 3 comunas de menos de 5.000 habitantes | Todas sobre el **10%** observado | INFOSISREC + Censo ([censo-sinim-y-prevencion-de-observaciones.md](../02-normativa-y-datos/censo-sinim-y-prevencion-de-observaciones.md)) |
| Informe mensual obligatorio, aunque no haya gasto | Si no se presenta, "se tendrá por no rendida" | Res. CGR 2/2026, art. 25 |
| Bloqueo de fondos nuevos si hay una rendición sin presentar | Confirmado | Res. 2/2026, art. 38 |
| Sanciones personales posibles al responsable | Suspensión o retención de remuneraciones | Res. 2/2026, art. 45 |
| El principal otorgante regional controla en Excel | **$38.300 millones** pendientes; la planilla de respaldo explica solo el **7–26%** | IF 968/2024 ([hallazgos-cgr-e-infraestructura-municipal.md](../02-normativa-y-datos/hallazgos-cgr-e-infraestructura-municipal.md)) |
| Dónde se concentra el dinero observado en las auditorías | Actividad no acreditada, falta de respaldo y gasto no pertinente | IF 743/2023, 622/2026 y 620/2026 |
| Madurez digital municipal | Las comunas rurales son las más bajas; solo el 19% tiene política de ciberseguridad | UDP 2026; estudio nacional 2025 |

**El dolor, en lenguaje simple:**

- El municipio se **atrasa** porque tiene muchos convenios, de muchos otorgantes, con reglas distintas.
- Rinde **incompleto** porque la factura sola no basta y nadie le dice qué evidencia falta.
- **Responde tarde** las observaciones.
- El resultado: **fondos bloqueados, dinero devuelto y funcionarios expuestos**.

---

## 4. Para quién

| Actor | Rol | Qué gana |
| --- | --- | --- |
| **Dirección de Administración y Finanzas (DAF)** | **Comprador principal.** Por ley es quien rinde (Res. 2/2026, art. 22) | Vencimientos bajo control, menos observaciones, respaldo ante sanciones |
| **SECPLAN y unidades ejecutoras** (Salud, Educación, Obras, DIDECO) | Usuarios que ejecutan y aportan la evidencia | Saben qué entregar y cuándo; menos idas y vueltas |
| **Unidad de Control** | Revisa por muestreo | Una herramienta de control interno (arts. 7 y 43) |
| **Alcalde y Concejo** | Vista resumida | Saber qué fondos están en riesgo |
| **Receptores privados intermedios** (corporaciones, organizaciones) | Rinden al municipio | Una lista clara de lo que deben entregar |
| **Gobierno Regional** (segunda etapa) | Otorgante, y posible operador regional del servicio | Ver la antigüedad de lo pendiente, que hoy no puede calcular |

---

## 5. Cómo funciona: los 6 pasos del ciclo de vida del convenio

```
 1 INGRESAR ─▶ 2 PLANIFICAR ─▶ 3 PREPARAR ─▶ 4 ENVIAR ─▶ 5 RESPONDER ─▶ 6 CERRAR Y APRENDER
 (la IA lee     (calendario     (checklist y    (una persona   (observaciones,   (biblioteca de
 el convenio)   y alertas)      revisión)       sube a SISREC) plazo, borrador)  observaciones)
                    └──────── Panel de riesgo y antigüedad de lo pendiente ────────┘
```

| Paso | Qué hace el sistema | Qué hace la persona |
| --- | --- | --- |
| **1. Ingresar** | La **IA lee el convenio** (PDF o foto) y extrae los 10 elementos del art. 26: plazos, ítems financiables, forma de rendir, restitución y otros. Marca lo que falta. Indica qué norma aplica (Res. 30 o Res. 2). | Confirma o corrige la ficha |
| **2. Planificar** | Calcula **todos los vencimientos**: informe mensual, revisión, respuesta a observaciones e informe final, con los plazos graduales 2027–2029. Envía alertas por correo o en la aplicación. | Asigna responsables |
| **3. Preparar** | **Checklist de evidencia por tipo de gasto.** Además: **reglas T1–T14**, cruces con SII y Mercado Público, cuadraturas, revisión de fotos y PDF, comparación de textos repetidos. Muestra un **semáforo**. | Completa lo que falta |
| **4. Enviar** | Arma el paquete listo para SISREC y revisa las firmas que corresponden. | **Lo sube a SISREC y firma** (el sistema nunca envía solo) |
| **5. Responder** | Registra la observación, **la IA la clasifica**, controla el plazo según el año (40 días hábiles en 2027, 30 en 2028 y 20 desde 2029) y propone un **borrador de respuesta** con los documentos que faltan. | Revisa, corrige y firma |
| **6. Cerrar y aprender** | Guarda cada observación en una **biblioteca por otorgante y fondo**, que genera reglas nuevas para los convenios siguientes. Propone una revisión corta "sin culpas". | Valida las reglas nuevas |
| **Transversal** | **Modelo de riesgo (H15)** por convenio y **antigüedad** de cada obligación pendiente | Prioriza dónde mirar |

### Ejemplo para una demo (municipio ficticio, sin logos)

> "Municipio de Valle Alto", 4.000 habitantes, 38 convenios activos con 7 otorgantes.
> 1. Se sube el PDF de un convenio FRIL. En 2 minutos aparece la ficha: vigencia, ítems y plazo de rendición. Falta la cláusula de restitución.
> 2. El calendario muestra 12 informes mensuales. Tres vencen esta semana, uno de ellos de un convenio **sin gasto este mes** (igual debe informarse).
> 3. En la rendición de marzo, el semáforo marca en rojo una factura anterior a la resolución, en amarillo 2 honorarios sin informe de actividades y en amarillo una foto de la obra con fecha de otro mes.
> 4. Se corrige, el semáforo queda en verde y la persona la sube a SISREC.
> 5. Llega una observación del otorgante. El sistema la clasifica como "actividad no acreditada", cuenta el plazo (40 días hábiles en 2027) y propone una respuesta con la lista de asistencia que falta.

---

## 6. Qué abarca (módulos)

| Módulo | MVP de tesis | Después |
| --- | --- | --- |
| Inventario de convenios y ficha extraída con IA (H1) | ✅ | Más tipos de documento |
| Motor de plazos (dos normas, plazos graduales por año) | ✅ | — |
| Calendario y alertas | ✅ (en la aplicación y por correo) | Otros canales en Chile |
| Checklist de evidencia por tipo de gasto | ✅ (honorarios, compras, obras, actividades) | Personalizable por otorgante |
| Reglas T1–T14 y semáforo | ✅ (las que no necesitan conectores) | — |
| Revisión de evidencia (metadatos, duplicados, textos repetidos) | ✅ | — |
| Cruces con SII, Mercado Público y registro de la Ley 19.862 | Simulados o a pedido | Conectores reales |
| Registro y clasificación de observaciones, con borrador | ✅ | — |
| Biblioteca de observaciones (aprendizaje) | Básica | Compartida entre municipios (anonimizada) |
| Modelo de riesgo H15 con datos públicos | ✅ (experimento de la tesis) | En producción |
| Antigüedad de lo pendiente y vista para el otorgante | Solo la vista municipal | Vista del Gobierno Regional |
| Modo papel (N0) y captura en terreno sin conexión | ✅ (captura con celular) | — |
| Conectores con ERP, SGM y expediente electrónico | ❌ | Opcionales |

**Fuera del alcance:**

- Fondos de funcionamiento permanente y transferencias autoejecutables (arts. 40 y 42).
- Contabilidad (la lleva el ERP).
- Enviar a SISREC en nombre del municipio.
- Fiscalizar a personas.

---

## 7. Qué considera (restricciones de diseño)

| Tema | Decisión | Detalle en |
| --- | --- | --- |
| **Normativa** | Res. CGR 2/2026 y Res. 30/2015 conviven por varios años; plazos graduales; SISREC obligatorio; firma electrónica avanzada | [normativa-res-2-2026-y-otros.md](../02-normativa-y-datos/normativa-res-2-2026-y-otros.md) |
| **Adaptabilidad** | Funciona con o sin las herramientas nuevas del Estado; para municipios grandes y pequeños; en 4 niveles (N0 papel, N1 planillas, N2–N3 sistemas) | [requisitos-adaptabilidad-municipios.md](../03-diseno/requisitos-adaptabilidad-municipios.md) |
| **Infraestructura débil** | El municipio solo necesita un **navegador y un celular**. Todo lo pesado corre en un servicio central. Interfaz liviana, subida reanudable, modo sin conexión | [hallazgos-cgr-e-infraestructura-municipal.md](../02-normativa-y-datos/hallazgos-cgr-e-infraestructura-municipal.md) |
| **Datos en Chile** | Documentos, respaldos, registros e IA dentro de Chile. Es más estricto que la ley (que no lo exige) | [informes-cgr-residencia-datos-ia-y-verificaciones.md](../02-normativa-y-datos/informes-cgr-residencia-datos-ia-y-verificaciones.md) |
| **IA** | Modelo abierto corriendo en Chile para leer y clasificar; modelos propios para el riesgo; adaptador intercambiable. **Ninguna IA de pago procesa hoy en Chile** | ídem |
| **Una persona decide** | El sistema sugiere y marca; nunca aprueba ni envía | — |
| **Sin culpas** | Las alertas dicen "revisar", no acusan. No se cruzan datos personales de funcionarios | — |
| **Datos personales** | Ley 21.719 (rige desde el 15-10-2027). No se procesan listas de beneficiarios ni datos de pacientes en el MVP | [normativa-res-2-2026-y-otros.md](../02-normativa-y-datos/normativa-res-2-2026-y-otros.md) |
| **Tesis separada de la práctica** | La tesis usa solo datos públicos y entrevistas con consentimiento, nunca datos internos del municipio de la práctica | [plan-practica-municipalidad-coquimbo.md](../06-validacion-y-practica/plan-practica-municipalidad-coquimbo.md) |
| **Demos** | Sin logos municipales ni oficiales; municipio ficticio | — |

---

## 8. Dónde está la IA y por qué es necesaria

| Componente | Tipo | Por qué no basta con reglas |
| --- | --- | --- |
| **H1: lectura de convenios** | Modelo de lenguaje abierto con salida en formato fijo y ajuste fino liviano | Cada otorgante redacta distinto; hoy alguien lo lee a mano |
| **Clasificación de observaciones y borrador de respuesta** | Modelo de lenguaje | Las observaciones son texto libre |
| **Pertinencia del gasto (T10) y evidencia de actividades (T9)** | Modelo de lenguaje como apoyo, con decisión humana | Es donde se concentra el monto observado y requiere interpretar |
| **H15: riesgo de observación o atraso** | ML propio (árboles potenciados vs. regresión logística) con INFOSISREC, Censo y SINIM | Prioriza en qué convenios mirar primero |
| **Anomalías** (montos atípicos, fraccionamiento, textos repetidos) | ML y estadística | Detecta patrones que una regla fija no ve |
| **Lectura de escaneos (OCR)** | Herramienta abierta | Para municipios que trabajan en papel |

Especificación completa (modelos M1–M9, KPI, experimentos E1–E9, MLOps): [ia-ml-kpi-especificacion.md](../03-diseno/ia-ml-kpi-especificacion.md).

Las **reglas** cubren lo que es seguro (fechas, sumas, firmas). **La IA cubre lo que hay que interpretar.** Esa combinación es más auditable que poner "IA en todo".

---

## 9. Diferenciación y competencia

| Alternativa | Qué hace | Qué le falta |
| --- | --- | --- |
| **Excel, correo, Trello** (el sustituto real) | Registro informal | No avisa, no lee convenios y se pierde con la rotación de personal |
| **SISREC / INFOSISREC** (Contraloría) | Recibe la rendición y muestra su estado | Es el destino: no prepara ni avisa antes |
| **ERP municipal** (privados, SGM de SUBDERE) | Contabilidad y presupuesto | No gestiona convenios ni evidencia |
| **Sistemas del controlador** (Colombia, Perú, Brasil) | Seguimiento desde el nivel central | Están del lado del que fiscaliza, no del municipio |
| **Software específico para convenios municipales en Chile** | No se encontró | Hay que confirmarlo en Mercado Público |

**Posicionamiento:** del lado del municipio, **antes de SISREC**, con la norma convertida en reglas, la evidencia por tipo de gasto y la IA en Chile.

**Riesgo de que "lo haga el Estado gratis":** mitigarlo integrándose con SISREC y con el SGM, en vez de competir con ellos. Una opción es ofrecerse como servicio regional (sección 10).

---

## 10. Modelo de negocio (hipótesis, no validado)

- **Suscripción como servicio** en una nube en Chile, con **precio escalonado por grupo SUBDERE**: las comunas pequeñas pagan menos.
- **Servicio regional:** el Gobierno Regional lo contrata para sus 15 comunas. Calza con la "articulación regional" que propone la UDP, y el Gobierno Regional también gana como otorgante.
- **Financiamiento posible** para municipios pequeños: fondos de modernización (SIFIM o FIGEM). Hay que verificarlo.
- **Expansión:** Perú (canon) y Colombia (regalías) tienen el mismo problema, el mismo idioma y datos abiertos. Se agregan conectores por país, no un producto nuevo.
- **Argumento de valor:** una sola restitución o un bloqueo de fondos cuesta más que la herramienta. Falta cuantificarlo.
- **Nada comercial durante la práctica.** No se contacta a otros municipios ni al Gobierno Regional hasta tener un prototipo.

---

## 11. Métricas

**Del producto (piloto futuro):**

- % de informes mensuales presentados a tiempo.
- Monto observado sobre lo rendido.
- Días para responder una observación.
- Monto restituido.
- Observaciones repetidas (el mismo tipo con el mismo otorgante).
- Cuántas observaciones reales tenían una alerta previa.

**De la tesis (medibles con datos públicos o sintéticos):**

| Hipótesis o prueba | Métrica |
| --- | --- |
| H1: extracción del convenio | Exactitud por campo contra un etiquetado manual |
| Reglas T1–T14 | Precisión y exhaustividad sobre expedientes sintéticos con errores sembrados |
| H15: riesgo | Desempeño (por ejemplo, AUC y precisión en el grupo de mayor riesgo) frente a una regla simple, separando por norma y por año |
| Clasificación de observaciones | Exactitud contra un etiquetado manual |
| Infraestructura débil | Funciona en un equipo de gama baja con conexión lenta (metas de RI-2) |

---

## 12. La tesis

- **Título tentativo:** "Copiloto con inteligencia artificial para la gestión y rendición de convenios de transferencia en municipios: diseño y evaluación con datos públicos de la Región de Coquimbo".
- **Objetivo general:** diseñar y evaluar un prototipo que ayude a los municipios a cumplir sus convenios de transferencia y a reducir observaciones, adaptable a municipios grandes y pequeños, digitalizados o no.
- **Objetivos específicos:**
  1. Modelar las obligaciones de la Res. 2/2026 como reglas.
  2. Extraer convenios con IA (H1).
  3. Predecir el riesgo de observación (H15).
  4. Verificar evidencia y detectar anomalías.
  5. Validar el funcionamiento con infraestructura débil.
- **Método:** Design Science Research (DSR) para el artefacto y CRISP-DM para los modelos.
- **Alcance reducido:** pilotado en la Región de Coquimbo y diseñado a escala nacional.
  - Muestra: Coquimbo, Ovalle, Paihuano, La Higuera y Río Hurtado.
  - Datos: solo públicos, más entrevistas con consentimiento.
- **Criterio de la muestra:** muestreo intencional estratificado (sección 12.1).
- **Entregables:**
  - prototipo web liviano;
  - modelos y conjunto de prueba;
  - taxonomía de observaciones T1–T14;
  - informe de evaluación.

### 12.1 Por qué estas cinco comunas (para justificar en la tesis)

**Tipo de muestreo:** intencional y estratificado. No busca representar estadísticamente a la región. Busca **cubrir la variedad** de situaciones que el diseño debe resolver.

**Estratos usados:**

1. Grupo de la tipología SUBDERE (tamaño y desarrollo).
2. Grupo de gradualidad de la Ley 21.180 (madurez digital exigida).
3. Ruralidad (Censo 2024).
4. Resultado de las rendiciones (observado sobre rendido, INFOSISREC 2023–2026).

| Comuna | SUBDERE | Ley 21.180 | Población 2024 | % rural | Observado / rendido | Premiada FIGEM 2023 | Qué representa |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| **Coquimbo** | 2 | B | 263.719 | 7,1 | 8,1% | Sí | Comuna grande: mucho **volumen** de convenios, con centro de informática |
| **Ovalle** | 3 | C | 118.696 | 20,5 | **2,0%** | Sí | Mejor resultado de la región: **caso de comparación** (qué hace bien) |
| **Paihuano** | 4 | C | 4.649 | 100,0 | 10,0% | No | Comuna pequeña y totalmente rural, de desarrollo medio |
| **La Higuera** | 5 | C | 4.335 | 74,7 | **16,3%** | Sí | La tasa de observación **más alta**; peso alto del royalty (12,5% del ingreso) |
| **Río Hurtado** | 5 | C | 4.334 | 100,0 | 12,8% | Sí | Comuna pequeña, rural y envejecida, que depende 70% del Fondo Común Municipal |

**Cómo se justifica:**

- **Cubre los cuatro grupos SUBDERE** presentes en la región (2, 3, 4 y 5), los dos grupos de la Ley 21.180 y todo el rango de ruralidad (7% a 100%).
- **Incluye casos extremos del resultado:** el mejor (Ovalle, 2,0%) y el peor (La Higuera, 16,3%). Esto permite contrastar prácticas.
- **Mezcla municipios premiados y no premiados por el FIGEM**, como indicador indirecto de gestión.
- **Sobrerrepresenta las comunas pequeñas** (3 de 5) porque son las de mayor riesgo y las que más exigen al diseño (infraestructura débil, papel).
- **La Serena queda fuera** porque repite el perfil de Coquimbo (grupo 2, B). Sirve como reemplazo si Coquimbo no se puede usar.
- **Reemplazos por estrato:** Illapel (3), Vicuña (4), y Combarbalá o Canela (5).

**Cuidado con Coquimbo:** es también el municipio de la práctica. En la tesis se usa **solo con datos públicos** (INFOSISREC, SINIM, Censo, convenios publicados), igual que las otras cuatro. Ningún dato interno de la práctica entra en la tesis.

**Limitación que hay que declarar:** con 5 comunas, los resultados por comuna describen, pero no generalizan. El modelo H15 se entrena con **todos los proyectos públicos** (región o país). Las 5 comunas se usan para los casos de estudio y las entrevistas.

---

## 13. Riesgos principales

| Riesgo | Mitigación |
| --- | --- |
| "Nadie lo pide": no se encontró un producto, quizá porque no hay demanda | Entrevistas de validación antes de construir más |
| La mezcla real de observaciones es distinta a la de las auditorías | Medir las observaciones de rutina (entrevistas, INFOSISREC) |
| El Estado agrega estas funciones a SISREC o al SGM | Integrarse con ellos; ser el lado del municipio; servicio regional |
| Calidad de la IA en documentos escaneados | Persona que confirma; OCR; métricas por campo |
| Licencia de los datos de INFOSISREC | Usarlos solo con fines académicos hasta confirmarla |
| Confusión entre la práctica y la tesis | Regla de oro: la tesis no usa datos internos |
| Que suene a fiscalización | Enfoque "sin culpas", decide una persona, sin cruces de datos personales |

---

## 14. Qué falta validar antes de seguir

1. **Entrevistas:**
   - ¿cuántos convenios maneja un municipio y quién los lleva?;
   - ¿cuáles son las 3 observaciones que más se repiten?;
   - equipos, internet y soporte;
   - ¿pagarían o lo financiaría el Gobierno Regional?
2. Mezcla real de tipos de observación (T1–T14).
3. Licencia de INFOSISREC y descarga de datos (pendiente de autorización).
4. Disponibilidad de FirmaGob para funcionarios municipales.
5. Confirmar que no existe un competidor (Mercado Público).

---

## 15. Elementos para presentar la solución

| Elemento | Estado |
| --- | --- |
| Frase de una línea y pitch de 30 segundos y de 2 minutos | ✅ En este documento |
| Ejemplo de demo con municipio ficticio | ✅ Sección 5 (guion) |
| Diagrama del ciclo de vida del convenio | ✅ ASCII; falta una versión gráfica |
| Tabla de evidencia con fuentes | ✅ Sección 3 |
| Preguntas difíciles y respuestas (abajo) | ✅ |
| Lámina de arquitectura (navegador → servicio central en Chile) | ✅ ASCII en [hallazgos-cgr-e-infraestructura-municipal.md](../02-normativa-y-datos/hallazgos-cgr-e-infraestructura-municipal.md) |
| Maqueta de pantallas (4 pantallas del MVP) | ✅ [maqueta/maqueta-mvp.html](../04-maqueta/maqueta-mvp.html), decisiones en [maqueta/README.md](../04-maqueta/README.md) |
| Presentación de diapositivas | ❌ Pendiente |

### Preguntas difíciles

- **"¿Esto no lo hace SISREC?"** No. SISREC recibe la rendición. Esto prepara la rendición antes, avisa y ayuda a responder.
- **"¿La IA decide si un gasto está bien?"** No. Marca qué revisar y explica por qué. Decide una persona.
- **"¿Dónde quedan nuestros datos?"** En Chile, incluida la IA. Nada sale del país.
- **"No tenemos departamento de informática."** No se necesita: basta un navegador y un celular.
- **"¿Y si trabajamos en papel?"** Funciona: checklist impreso y fotos con el celular.
- **"¿Esto es para encontrar culpables?"** No. Busca que la rendición llegue bien a la primera. No cruza datos de funcionarios.
- **"¿Cuánto cuesta?"** Aún no está definido. La idea es un precio escalonado por tamaño de comuna, o un servicio regional.
