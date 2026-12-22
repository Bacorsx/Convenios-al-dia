# Crítica destructiva 2: ¿problema que se paga o molestia política?

Fecha: 15 de diciembre de 2026. Ataca [producto-v3.md](../../FichaDelVecino/investigacion/producto-v3.md) y [producto-v3-1-autoridades-niveles-factores.md](../../FichaDelVecino/investigacion/producto-v3-1-autoridades-niveles-factores.md). Continúa [critica-destructiva.md](../../FichaDelVecino/investigacion/critica-destructiva.md).

**Gravedad:** 🔴 puede matar el proyecto · 🟠 grave pero corregible · 🟡 molesto.

## 1. Hechos nuevos que cambian el análisis

| Hecho | Fuente | Efecto |
| --- | --- | --- |
| SUBDERE: los municipios **"solo informan, no rinden"** el royalty; al ser de libre disposición, **la rendición se hace ante el concejo** | [El Desconcierto, entrevista SUBDERE](https://eldesconcierto.cl/2025/03/29/subdere-francisca-perales) | La "rendición" a SUBDERE es un **formulario informativo**, no una rendición con consecuencias |
| El CPLT reconoce que **no hay obligación expresa de transparencia activa** para estos aportes; solo informar a SUBDERE | [Informe CPLT](https://www.consejotransparencia.cl/wp-content/uploads/fiscalizacion_ta/2025/09/Informe_Royalty_Julio_fisc-aplicada_v2.pdf) | Incumplir **no tiene sanción clara**; el 61 % que no publica no arriesga nada concreto |
| **No se encontró** ninguna sanción ni retención de fondos por no informar | Búsqueda propia (no concluyente) | Si no hay castigo, el dolor es bajo |
| Al 9 de julio de 2026, los municipios habían **usado el 66,44 %** de los fondos 2025 con asignación presupuestaria | [Emol](https://www.emol.com/noticias/Nacional/2026/04/26/1197992/recursos-royalty-municipios-gastos-fiscalizacion.html) (cifra citada en resultados de búsqueda; verificar) | **El dinero sí se gasta.** "No se ejecuta" no es el problema central del royalty |
| El royalty se usa en camiones, canchas, equipamiento, eventos, celebraciones y funerales | [SUBDERE](https://www.subdere.gov.cl/node/84033), [CIPER](https://www.ciperchile.cl/2025/10/02/en-que-se-gasto-el-royalty-minero-en-las-comunas-centro-norte-del-pais/) | **Gran parte del royalty no son obras**: el modelo H6 no aplica a esa parte |
| No se encontró en Chile una licitación municipal de "software de seguimiento de inversión de SECPLAN" | Búsqueda propia (no concluyente; revisar Mercado Público directamente) | No hay evidencia de **gasto existente** en esta categoría |

## 2. Destrucción de la v3.1

### 2.1 Foco y alcance

| # | Crítica | Gravedad |
| --- | --- | --- |
| A1 | **La v3.1 repite el error que la primera crítica señaló.** En una iteración se sumaron: 5 vistas por nivel, vista de empalme, anexo del Acta de Traspaso, regresiones, simulación, mercado local y 10 factores. El "alcance congelado" duró un día | 🔴 |
| A2 | **El núcleo técnico no calza con el uso real del royalty.** H6 predice el riesgo de **obras licitadas**; el royalty se gasta mucho en **bienes, servicios y eventos**. La tesis y el producto quedan acoplados por un caso de uso que **no es mayoritariamente de obras** | 🔴 |
| A3 | **El problema "no se ejecuta" se debilita:** el 66 % de los fondos 2025 ya estaba usado a mediados de 2026. El problema real del royalty es **en qué se gasta** (calidad del gasto), justo lo que el v3 decidió **no** tocar para evitar el conflicto político | 🔴 |

### 2.2 Autoridades nuevas y existentes

| # | Crítica | Gravedad |
| --- | --- | --- |
| B1 | **Uso episódico:** el traspaso ocurre cada 4 años. No sostiene una suscripción anual | 🟠 |
| B2 | **Incentivos invertidos:** el Acta la entrega el alcalde **saliente**, que es quien tiene menos interés en mostrar el detalle. El alcalde **entrante** lo quiere para mostrar "lo que dejó el anterior". La "neutralidad" es ingenua: el anexo será **un arma en la transición** | 🔴 |
| B3 | Un alcalde en ejercicio que piensa reelegirse **no quiere** un registro ordenado de lo que no ejecutó, disponible para su sucesor o rival | 🟠 |
| B4 | El "recordatorio del período electoral" pone al proveedor en terreno de cumplimiento electoral: responsabilidad legal y riesgo de error | 🟡 |

### 2.3 Niveles de usuario

| # | Crítica | Gravedad |
| --- | --- | --- |
| C1 | **Los alcaldes no usan tableros.** Leen lo que su administrador les resume. La vista "estratégica" es para la demo, no para el uso | 🟠 |
| C2 | **La vista del concejo revive la crítica del arma política:** el concejal opositor tendrá una herramienta oficial para fiscalizar al alcalde. El alcalde (comprador) no la querrá habilitar | 🔴 |
| C3 | Cinco vistas × mantenimiento × capacitación = costo que una startup no sostiene, para un producto de ticket bajo | 🟠 |

### 2.4 Predicciones y regresiones

| # | Crítica | Gravedad |
| --- | --- | --- |
| D1 | **H6b (atraso y sobrecosto) depende de datos que no se han verificado.** OCDS tiene 541 modificaciones en 70.317 contratos: muy pocas para una regresión de sobrecosto | 🟠 |
| D2 | **Simular la cartera multiplica la incertidumbre:** probabilidades de un modelo con AUC 0,75 combinadas en un "% que se ejecutará" darán rangos tan amplios que no sirven para decidir | 🟠 |
| D3 | **La regresión explicativa entre comunas** (capacidad, ruralidad) es interesante para la tesis, pero **nadie la paga**: es un estudio, no un producto | 🟡 |

### 2.5 Empresas locales

| # | Crítica | Gravedad |
| --- | --- | --- |
| E1 | **"Cuánto del royalty quedó en la comuna"** invita a la acusación de **clientelismo**: el alcalde que contrata "local" a menudo contrata a conocidos. El indicador puede volverse contra él | 🟠 |
| E2 | El domicilio tributario **no es** "empresa local" (sucursales, empresas de papel). El indicador es fácil de manipular y difícil de defender | 🟠 |
| E3 | La preferencia local solo aplica **bajo 500 UTM** y la Compra Ágil **hasta 100 UTM**: el sistema ayuda en compras chicas, donde el valor por compra es bajo | 🟡 |

### 2.6 Otros factores

| # | Crítica | Gravedad |
| --- | --- | --- |
| F1 | Cada factor es una **fuente nueva que integrar y mantener** (INE, CChC, Senapred, Cochilco, Censo...). Es el mismo problema de conectores de la primera crítica, ahora con datos externos | 🟠 |
| F2 | Más variables no mejoran la decisión si el modelo base no está validado. **Primero H6 funcionando; después factores** | 🟡 |

## 3. ¿Problema que se paga o molestia política?

### 3.1 Prueba del problema pagable

Un problema se paga cuando quien **sufre el problema** es **el mismo que tiene presupuesto**, el dolor es **frecuente e intenso**, no resolverlo tiene **consecuencias concretas** y **ya se gasta algo** en resolverlo (consultores, horas, planillas).

| Criterio | Royalty (Cartera Royalty) | Evaluación |
| --- | --- | --- |
| ¿Quién sufre el problema? | El **CPLT, la prensa, los vecinos, la oposición y SUBDERE** quieren saber en qué se gastó. El municipio no sufre: gasta y "solo informa" | ❌ El que sufre **no** es el que paga |
| ¿Hay consecuencia por no resolverlo? | Sin sanción clara por no informar ni publicar | ❌ |
| ¿Frecuencia? | Informe anual a SUBDERE; uso diario bajo | ❌ |
| ¿Intensidad? | Molestia reputacional ocasional (nota de prensa, ranking del CPLT) | ⚠️ Baja a media |
| ¿Gasto existente? | No se encontró gasto en software de este tipo; se resuelve con planillas y la SECPLAN | ❌ |
| ¿Hay sustituto gratis? | Módulo de SUBDERE + Excel; SUBDERE puede agregar campos | ❌ |

**Veredicto:** el royalty, **como problema de seguimiento y rendición**, es **una molestia política, no un problema que se paga**. Es una "vitamina", no un "analgésico". El dolor lo sienten los fiscalizadores y la opinión pública, no el comprador.

### 3.2 Tamaño del mercado (cálculo grueso)

- 309 municipios beneficiarios × $5 millones por año (precio optimista para una comuna chica) = **~$1.545 millones de pesos por año** si **todos** compraran (≈ US$ 1,6 millones).
- Con una penetración realista del 10–20 %: **$150 a $300 millones de pesos por año**.
- **Conclusión:** como producto **solo de royalty**, el mercado chileno alcanza para una empresa muy pequeña, no para un emprendimiento escalable. *Precio supuesto, no validado.*

### 3.3 Dónde sí hay dolor que se paga (hipótesis por verificar)

| Candidato | ¿Quién sufre y paga? | Consecuencia concreta | Evidencia hoy | Calificación preliminar |
| --- | --- | --- | --- | --- |
| **Transferencias con plazo** (FNDR, FRIL, PMU, PMB, convenios ministeriales) que el municipio **puede perder o debe reintegrar** si no ejecuta a tiempo | SECPLAN y DAF del municipio (pierden plata) | **Reintegro de fondos**, proyectos caídos, observaciones de la Contraloría | Parcial: FNDR con 89,5 % de ejecución y 29 proyectos con dificultades en la región ([escaneo](../../FichaDelVecino/investigacion/escaneo-decisiones-region-coquimbo.md)). **Falta: montos de reintegros municipales** | **Alta**, si se confirma el reintegro |
| **Ejecución de la cartera del GORE** (FNDR, reconstrucción por $18.609 millones) | **El GORE**: tiene presupuesto grande y metas de ejecución que se evalúan públicamente | Presupuesto no ejecutado se pierde o se reasigna; costo político concreto | Media | **Alta** (es el plan B de la v3) |
| **Responsabilidad administrativa de funcionarios** (Finanzas, Control, SECPLAN) ante observaciones y sumarios | Los funcionarios, no la autoridad | Sumarios y responsabilidad personal | Baja (por investigar) | Media: es un dolor real, pero el funcionario no compra software |
| **Inversión social de las mineras** en las comunas (reporte de impacto, licencia social) | **Las mineras**: tienen presupuesto y deben reportar impacto (ESG) | Riesgo reputacional y de licencia para operar; exigencias de reporte | Baja (por investigar) | Media a alta; **es otro producto y otro comprador** |
| Royalty: seguimiento y rendición | Nadie con presupuesto y dolor | — | Esta crítica | **Baja** |

## 4. Qué sobrevive

1. **El núcleo técnico sobrevive intacto:** H6 (riesgo de ejecución de obras al adjudicar) + H1 (lectura de convenios con IA). Ningún país lo ofrece ([benchmark](../../FichaDelVecino/investigacion/benchmark-internacional-cartera-royalty.md)).
2. **El caso de aplicación "royalty" no sobrevive como producto principal.** Puede quedar como **una fuente de financiamiento más** dentro de una herramienta mayor, no como la razón de compra.
3. **El reencuadre más prometedor:**

> **"No pierda los fondos que ya ganó":** gestión de los **convenios de transferencia con plazo** (FNDR, FRIL, PMU, PMB, ministeriales y royalty) y de las **obras** que financian, con lectura automática de convenios (H1), alerta de plazos y riesgo de ejecución (H6). **Compradores:** SECPLAN municipal (dolor: perder o reintegrar fondos) y GORE (dolor: metas de ejecución).

   - Usa exactamente el mismo núcleo de la tesis.
   - El dolor es **dinero perdido**, no reputación.
   - El GORE tiene **presupuesto** y es tanto comprador como canal.
   - Cuidado: esto **reduce** el alcance de la v3.1. La vista de empalme y el mercado local quedan para después.

4. **De la v3.1 solo vale la pena conservar:**
   - el **calendario de plazos** (es el centro del nuevo encuadre);
   - una **vista resumida para la autoridad** y una **de trabajo para SECPLAN** (dos vistas, no cinco).
   - Todo lo demás vuelve a la hoja de ruta.

## 5. Qué hay que confirmar antes de decidir (orden de prioridad)

1. **¿Cuánto dinero reintegran o pierden los municipios por no ejecutar transferencias a tiempo?** Fuentes: Contraloría, SUBDERE, GORE, DIPRES, ejecución de convenios en SINIM o transparencia. **Es la prueba clave**: si el monto es grande, hay problema que se paga.
2. **Entrevistas (5–8) con la pregunta correcta:** no "¿le serviría esto?", sino *"¿cuándo fue la última vez que perdieron o casi perdieron un fondo por plazos? ¿Cuánto? ¿Qué hicieron?"* y *"¿en qué gastan hoy para evitarlo (consultores, horas extra)?"*.
3. **Buscar gasto existente** en Mercado Público: consultorías de apoyo a la SECPLAN, formulación y seguimiento de proyectos, asesorías para rendición de convenios. Si los municipios ya pagan consultores por esto, **ese es el presupuesto que se reemplaza**.
4. **Preguntar al GORE de forma indirecta** (documentos públicos: cuenta pública, actas del consejo regional): ¿cuáles son sus metas de ejecución y qué pasa si no se cumplen?

## 6. Decisión que se propone

| Opción | Descripción | Recomendación |
| --- | --- | --- |
| **A. Mantener Cartera Royalty** | Producto centrado en el royalty | ❌ No: es una molestia política, el mercado es chico y SUBDERE lo puede reemplazar |
| **B. "No pierda los fondos": transferencias con plazo + obras** | Mismo núcleo H6 + H1; comprador SECPLAN y GORE | ✅ **Sí, sujeto a la verificación 1** (montos de reintegro) |
| C. Alerta de obras solo para el GORE | El plan B de la v3 | Se mantiene como opción si B no se confirma en los municipios |
| D. Impacto de la inversión social minera | Otro producto, otro comprador | Explorar aparte; no mezclar con la tesis |

**La tesis no cambia:** H6 + H1 con datos públicos. Lo que cambia es **a quién se le vende y por qué dolor**.
