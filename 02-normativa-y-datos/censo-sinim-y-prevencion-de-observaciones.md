# Censo 2024, SINIM y prevención de observaciones

Fecha: 16 de diciembre de 2026. Dos partes:

1. Datos públicos del Censo 2024 y de SINIM para las 15 comunas de la Región de Coquimbo, cruzados con INFOSISREC.
2. Cómo agregar a "Convenios al día" un módulo que **evite observaciones** y ayude a **responderlas mejor**.

Complementa [segmentacion-comunas-region-coquimbo.md](segmentacion-comunas-region-coquimbo.md), [normativa-res-2-2026-y-otros.md](normativa-res-2-2026-y-otros.md) y [requisitos-adaptabilidad-municipios.md](../03-diseno/requisitos-adaptabilidad-municipios.md).

---

## Parte 1. Censo 2024 y SINIM por comuna

### Fuentes

- **Reportes comunales 2026 de la BCN** ([ejemplo: Coquimbo](https://www.bcn.cl/siit/reportescomunales/comunas_v.html?anno=2026&idcom=4102)). Reúnen en una misma página:
  - el Censo 2017 y 2024 del INE;
  - CASEN 2024;
  - los datos municipales de SINIM (SUBDERE) de 2023 a 2025.
- Datos leídos en pantalla el 16-12-2026. No se descargó ningún archivo.
- Para citar en la tesis, conviene contrastar con la fuente primaria: [datos.sinim.gov.cl](https://datos.sinim.gov.cl/datos_municipales.php) y la [base del Censo 2024 del INE](https://www.ine.gob.cl/sala-de-prensa/prensa/general/noticia/2025/12/04/ine-publica-base-de-datos-del-censo-de-poblaci%C3%B3n-y-vivienda-2024).

### 1.1 Población y territorio (Censo 2024 y CASEN 2024)

| Comuna | Grupo SUBDERE | Población 2024 | Variación vs 2017 | % ruralidad | Índice de adultos mayores | Pobreza por ingresos / multidimensional (%) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Coquimbo | 2 | 263.719 | +15,8% | 7,1 | 67,7 | 19,7 / 18,7 |
| La Serena | 2 | 250.141 | +13,2% | 12,0 | 72,8 | 18,2 / 13,2 |
| Ovalle | 3 | 118.696 | +6,7% | 20,5 | 77,9 | 23,5 / 17,9 |
| Illapel | 3 | 32.009 | +3,8% | 36,1 | 94,3 | 19,4 / 15,1 |
| Andacollo | 3 | 11.566 | +4,7% | 16,7 | 92,9 | 23,2 / 23,6 |
| Los Vilos | 4 | 22.879 | +7,0% | 21,4 | 83,7 | 25,9 / 21,6 |
| Vicuña | 4 | 28.047 | +1,0% | 41,7 | 85,1 | 26,4 / 15,4 |
| Paihuano | 4 | 4.649 | +3,4% | 100,0 | 105,9 | 22,3 / 19,7 |
| Monte Patria | 5 | 29.997 | −2,5% | 53,2 | 92,5 | 24,7 / 21,8 |
| Salamanca | 5 | 27.823 | −5,2% | 44,5 | 86,6 | 18,3 / 14,6 |
| Combarbalá | 5 | 12.954 | −2,8% | 57,5 | 148,3 | 26,0 / 18,3 |
| Punitaqui | 5 | 12.076 | +10,2% | 53,5 | 93,8 | 25,6 / 25,6 |
| Canela | 5 | 9.639 | +6,0% | 79,6 | 155,3 | 22,9 / 25,0 |
| La Higuera | 5 | 4.335 | +2,2% | 74,7 | 100,3 | 30,0 / 35,7 |
| Río Hurtado | 5 | 4.334 | +1,3% | 100,0 | 173,7 | 23,7 / 22,0 |
| **Región** | | **832.864** | **+9,9%** | **19,8** | **77,6** | **20,7 / 17,0** |

Notas:

- El índice de adultos mayores compara la población de 65 años o más con la de 0 a 14 años. Sobre 100, hay más personas mayores que niños.
- La pobreza comunal de CASEN usa estimación para áreas pequeñas. En comunas pequeñas el margen de error es alto, así que sirve como contexto, no como variable fina.

### 1.2 Finanzas municipales (SINIM 2025, montos sin corrección monetaria)

| Comuna | Ingreso total 2025 (MM$) | Disponibilidad por habitante (M$) | % Fondo Común Municipal | % ingresos propios permanentes | % transferencias | Fondos puente royalty 2025 (MM$) | Royalty / ingreso total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| La Serena | 116.159 | 428 | 14,8 | 33,6 | 39,9 | 1.606 | 1,4% |
| Coquimbo | 93.288 | 333 | 35,8 | 52,7 | 24,1 | 1.452 | 1,6% |
| Ovalle | 43.563 | 348 | 48,9 | 25,0 | 18,7 | 1.217 | 2,8% |
| Illapel | 13.459 | 407 | 68,6 | 16,6 | 7,3 | 1.748 | 13,0% |
| Andacollo | 8.277 | 699 | 67,0 | 20,4 | 6,9 | 1.992 | **24,1%** |
| Los Vilos | 22.653 | 919 | 60,1 | 15,6 | 20,3 | 1.207 | 5,3% |
| Vicuña | 19.147 | 624 | 52,1 | 16,6 | 24,5 | 496 | 2,6% |
| Paihuano | 7.644 | 1.622 | 50,3 | 15,2 | 21,8 | 310 | 4,1% |
| Monte Patria | 15.050 | 460 | 70,2 | 11,3 | 13,4 | 1.663 | 11,0% |
| Salamanca | 16.610 | 552 | 45,3 | 25,9 | 18,1 | 1.416 | 8,5% |
| Combarbalá | 8.075 | 583 | **81,0** | 9,0 | 5,0 | 1.276 | 15,8% |
| Punitaqui | 7.103 | 564 | 75,0 | 13,5 | 7,0 | 1.110 | 15,6% |
| Canela | 7.562 | 797 | 65,9 | 14,8 | 13,2 | 949 | 12,5% |
| La Higuera | 8.303 | 1.826 | 49,4 | 21,2 | 13,4 | 1.041 | 12,5% |
| Río Hurtado | 4.870 | 1.135 | 70,3 | 11,8 | 8,4 | 319 | 6,6% |

Notas:

- Los porcentajes de SINIM no suman 100: el Fondo Común Municipal se cuenta dentro de los ingresos propios y también por separado.
- **Fondos puente del royalty** = Fondo Comunas Mineras + Fondo de Equidad Territorial, según SINIM.
- **% transferencias** es lo que entra al presupuesto municipal como transferencia. **No es lo mismo** que el monto de INFOSISREC: parte de los convenios se maneja como fondos de terceros, y INFOSISREC además cuenta a ejecutores privados.
- **Educación:**
  - En SINIM, Coquimbo, Andacollo y La Higuera figuran como "Administra MINEDUC" en 2023, 2024 y 2025. Se interpreta como educación ya traspasada a un Servicio Local de Educación Pública, pero falta confirmarlo.
  - En La Serena (desde 2024) y en Paihuano y Vicuña (desde 2025) también aparece "Administra MINEDUC".
  - Las demás comunas aún administran educación con su propio departamento.
  - Implicancia: en esas comunas los convenios de educación siguen siendo del municipio.
- **Salud:**
  - La Serena la administra mediante una corporación (receptor privado; ver Res. 2/2026, art. 32).
  - Andacollo figura "Sin servicio".
  - El resto la administra con un departamento municipal.

### 1.3 Lo que muestra el cruce (descriptivo, n = 15)

Junto a la tasa de observación de INFOSISREC (monto observado / monto rendido, 2023–2026, de [segmentacion-comunas-region-coquimbo.md](segmentacion-comunas-region-coquimbo.md)):

| Tamaño de la comuna | Comunas | Observado / rendido |
| --- | --- | --- |
| Menos de 5.000 habitantes | La Higuera, Río Hurtado, Paihuano | 16,3% · 12,8% · 10,0% |
| De 5.000 a 35.000 | Andacollo, Canela, Punitaqui, Combarbalá, Los Vilos, Vicuña, Salamanca, Monte Patria, Illapel | entre 1,4% y 9,6% |
| Más de 100.000 | Ovalle, La Serena, Coquimbo | 2,0% · 10,3% · 8,1% |

Lecturas, a validar como hipótesis:

1. **Las tres comunas más pequeñas superan el 10% de monto observado.** En SINIM tienen la mayor disponibilidad por habitante (más de M$1.000), pero muy poco personal en términos absolutos.
   - Hipótesis: lo que determina las observaciones es la **capacidad administrativa** (pocas personas que hacen de todo), no la falta de dinero.
2. **Depender del Fondo Común Municipal no explica las observaciones.**
   - Las comunas con más de 65% de dependencia (Combarbalá, Punitaqui, Monte Patria, Illapel, Andacollo, Canela, Río Hurtado) tienen tasas de 1,4% a 12,8%, en su mayoría bajas.
   - Conviene no usar esa dependencia como variable principal.
3. **El royalty pesa mucho en las comunas pequeñas y medianas:**
   - representa el 24% del ingreso en Andacollo;
   - y del 11% al 16% en Combarbalá, Punitaqui, Illapel, Canela, La Higuera y Monte Patria.
   - Una observación sobre esos fondos afecta mucho más a esos municipios que a La Serena o Coquimbo (1,4–1,6%).
4. **La Serena y Coquimbo son excepciones por tamaño:** tienen mucho monto y una tasa media-alta. El dolor allí es el **volumen** (cientos de convenios). En las comunas pequeñas, el dolor es la **capacidad**.
5. **Ruralidad y envejecimiento** (Río Hurtado, Paihuano, Canela y Combarbalá) dificultan las actividades presenciales con beneficiarios. Esto puede generar observaciones en el **informe de ejecución de actividades**, no solo en el financiero. Esto todavía hay que verificarlo.

**Cuidado:** son 15 comunas. Esto describe el panorama, pero no prueba causas. Para H15 hay que usar la unidad "proyecto" (miles de filas), no la comuna.

### 1.4 Variables públicas para H15 (modelo de riesgo)

| Variable | Fuente | Nivel |
| --- | --- | --- |
| Población 2024, % rural, índice de adultos mayores | Censo 2024 | Comuna |
| Grupo SUBDERE, grupo Ley 21.180 | Res. SUBDERE 15/2023, DFL 1/2020 | Comuna |
| Ingreso total, disponibilidad por habitante, % Fondo Común Municipal, % transferencias, peso del royalty | SINIM | Comuna y año |
| Educación y salud: departamento, corporación o traspasado | SINIM | Comuna y año |
| Personal municipal (planta y contrata, profesionales) | SINIM (pendiente) | Comuna y año |
| Fondo, otorgante, monto, plazo, estado, monto observado | INFOSISREC | Proyecto |
| Convenios simultáneos del mismo receptor | Calculado desde INFOSISREC | Proyecto |

---

## Parte 2. Módulo "Rendición sin observaciones"

### 2.1 Qué es una observación según la Res. 2/2026

**Flujo (art. 25):**

1. El otorgante revisa en 60 días hábiles (80 en 2027).
2. Si observa, el municipio tiene un plazo para responder o subsanar: **40 días hábiles en 2027, 30 en 2028 y 20 desde 2029** (2° transitorio).
3. Luego el otorgante aprueba o rechaza (40, 30 y 20 días según el año).
4. Lo rechazado o no rendido **debe restituirse** (art. 44).

**Qué revisa el otorgante (art. 21):** la materialización de las operaciones, el cumplimiento de la normativa y del convenio, la veracidad, la **autenticidad de los documentos**, la **exactitud aritmética y contable**, y que el gasto sea coherente con las funciones del receptor.

**Fuente:** [Res. CGR 2/2026, BCN](https://www.bcn.cl/leychile/navegar?idNorma=1220649).

### 2.2 Tipos de observación (taxonomía inicial)

Construida a partir de los artículos de la Res. 2/2026 y de casos públicos de la Contraloría. **No es una lista oficial.** Hay que validarla en entrevistas y con ejemplos reales.

| # | Tipo | Base normativa | Ejemplo | ¿Se puede prevenir antes de enviar? |
| --- | --- | --- | --- | --- |
| T1 | **Informe faltante o fuera de plazo** (mes sin gasto no informado, falta el informe de actividades) | Art. 25 n° 2: "se tendrá por no rendida" | Se rinde lo financiero, pero no lo de actividades | **Sí, con certeza:** calendario y vencimientos |
| T2 | **Gasto fuera del período** (antes de la total tramitación o después del plazo de ejecución) | Art. 36; art. 26 (plazos) | Factura anterior a la resolución aprobatoria | **Sí:** regla de fechas |
| T3 | **Gasto no financiable o fuera de ítem** (no está en el convenio o excede el presupuesto aprobado sin modificación) | Art. 26 n° 3; art. 39 | Comprar equipos con un ítem de operación | **Sí**, si el convenio está extraído (H1) |
| T4 | **Respaldo insuficiente o no auténtico** (papel escaneado sin autentificar, falta firma, documento ilegible) | Arts. 10, 11 y 13 | PDF escaneado sin firma del ministro de fe | **Sí:** revisar tipo de documento y firma |
| T5 | **Firma incorrecta** (informe financiero sin firma electrónica avanzada) | Art. 27; art. 12 | Firma simple en el informe final | **Sí:** regla por tipo de informe |
| T6 | **Error aritmético o de cuadratura** (egresos ≠ informe; saldo ≠ recibido − invertido) | Art. 21; art. 25 n° 2 | El saldo del mes no cuadra con el del mes siguiente | **Sí:** cálculo automático |
| T7 | **Falta origen o imputación** (no se indica el proyecto, programa o cuenta extrapresupuestaria) | Art. 24, inciso final | Comprobante sin código de proyecto | **Sí:** campo obligatorio |
| T8 | **Documento duplicado** (misma factura en dos convenios o dos meses) | Art. 21 (veracidad) | Factura de un mismo proveedor rendida dos veces | **Sí:** RUT emisor + folio + monto |
| T9 | **Actividad no acreditada** (sin evidencia de recepción conforme, listas o fotos; avance que no corresponde) | Art. 24 n° 2; arts. 34 y 35 | Taller sin lista de asistencia | **En parte:** checklist de evidencia por tipo de actividad |
| T10 | **Gasto incoherente con el objetivo** (no corresponde al fin del convenio) | Art. 21 (armonía con funciones) | Gasto de representación en un proyecto de agua potable | **En parte:** alerta de la IA, decide una persona |
| T11 | **Receptor privado intermedio sin respaldos** (corporaciones, fundaciones, organizaciones vecinales) | Arts. 32 a 35 | Subvención a una fundación sin rendición (casos [Graneros](https://www.elrancaguino.cl/2026/02/26/contraloria-detecta-358-millones-sin-rendir-por-fundacion-municipal-de-graneros/) y [Vitacura](https://www.emol.com/noticias/Nacional/2023/09/07/1106551/contraloria-objeta-4500millones-vitacura-torrealba.html)) | **En parte:** seguimiento al tercero, no solo al municipio |

**Ampliación:** la revisión de los informes de Contraloría de la región agregó **T12** (rendición aprobada que no está en la contabilidad) y **T13** (pago de facturas cedidas). Ver [informes-cgr-residencia-datos-ia-y-verificaciones.md](informes-cgr-residencia-datos-ia-y-verificaciones.md).

**Hipótesis de valor:** de T1 a T8 se pueden detectar con **reglas deterministas** antes de enviar. Si esos tipos son la mayoría de las observaciones reales, el módulo previene buena parte sin necesitar IA. La IA se reserva para lo que exige leer texto: el convenio (T3), las actividades (T9), la coherencia (T10) y la respuesta a observaciones.

### 2.3 Diseño del módulo: tres momentos

```
 ANTES DE ENVIAR              AL RECIBIR OBSERVACIÓN          DESPUÉS (aprender)
 ┌─────────────────────┐      ┌───────────────────────┐       ┌──────────────────────┐
 │ Pre-revisión         │      │ Clasificar observación │       │ Biblioteca de        │
 │ - reglas T1–T8       │ ───▶ │ (taxonomía T1–T11)     │ ───▶  │ observaciones por    │
 │ - IA T3, T9, T10     │      │ Plazo de 20 días       │       │ otorgante y fondo    │
 │ Semáforo de riesgo   │      │ Borrador de respuesta  │       │ = nuevas reglas      │
 │ (H15)                │      │ + documentos faltantes │       │ Revisión "sin culpas"│
 └─────────────────────┘      └───────────────────────┘       └──────────────────────┘
```

**1. Antes de enviar: pre-revisión**

- **Reglas deterministas (T1–T8):**
  - fechas contra la total tramitación y el plazo de ejecución;
  - ítem contra el presupuesto del convenio;
  - cuadratura;
  - duplicados;
  - firma según el tipo de informe;
  - documento electrónico o papel digitalizado;
  - campos de origen e imputación.
- **La IA lee el convenio (H1)** y arma una **ficha de reglas por convenio**: los 10 elementos del art. 26, los gastos financiables y las condiciones especiales del art. 39. Las reglas se aplican sobre esa ficha.
- **La IA sugiere el ítem** de cada documento de gasto y avisa cuando no calza (T3) o cuando el gasto no es coherente con el objetivo (T10).
- **Checklist de evidencia de actividades (T9)** por tipo de actividad: obra, taller, compra o servicio.
- **Semáforo** por rendición:
  - verde: sin hallazgos;
  - amarillo: hallazgos que se pueden subsanar;
  - rojo: hallazgos que bloquean el envío.
  - El modelo de H15 suma una probabilidad de observación por convenio, para priorizar la revisión humana.
- **Una persona decide siempre.** El sistema no aprueba ni envía a SISREC.

**2. Al recibir una observación**

- Se registra la observación (texto del otorgante). Se puede copiar desde SISREC o desde el oficio en papel.
- **La IA la clasifica** en T1–T11 y extrae qué piden y para qué fecha.
- **Plazo de respuesta** de 40 días hábiles en 2027, 30 en 2028 y 20 desde 2029, con alertas a SECPLAN o a la unidad ejecutora y a Finanzas.
- **Borrador de respuesta** con los documentos que faltan, tomado de la ficha del convenio y del expediente. Una persona lo revisa y firma.

**3. Después: aprender sin culpas**

- Cada observación resuelta queda en una **biblioteca por otorgante y fondo**, por ejemplo: "El GORE en FRIL observa la falta de fotos georreferenciadas del avance".
- La biblioteca **crea reglas o puntos de checklist nuevos** para los convenios siguientes del mismo tipo.
- **Revisión breve sin culpas** al cerrar el convenio: qué se observó, por qué, qué regla se agregó. Habla de procesos, no de personas.
- Así el sistema mejora con el uso de cada municipio. **Esto también es aprendizaje automático**, pero se mide como "reglas nuevas que evitaron repeticiones".

### 2.4 Cómo se adapta según el municipio

| Situación | Cómo funciona el módulo |
| --- | --- |
| **Papel (N0)** | Checklist imprimible por convenio, generado desde la ficha. Se fotografía la carpeta y la IA revisa lo que pueda leer. Avisa que el papel digitalizado es **copia simple** (art. 10) y necesita autentificación. |
| **Planillas (N1)** | Importa la planilla de egresos y corre las reglas T2, T3, T6, T7 y T8. |
| **ERP o expediente electrónico (N2–N3)** | Conectores opcionales que leen egresos y documentos. Las reglas son las mismas. |
| **Municipio pequeño** | Modo simple: solo semáforo, vencimientos y checklist. Una sola persona ve todo. |
| **Municipio grande** | Modo completo: bandejas por unidad, biblioteca compartida y reportes para la jefatura (art. 43, control interno). |
| **Sin herramientas nuevas del Estado** | Todo funciona sin SISREC conectado: el usuario copia el estado y las observaciones. |

### 2.5 Requisitos nuevos

| Código | Requisito |
| --- | --- |
| RO-1 | Ficha de reglas por convenio, extraída por IA y confirmada por una persona (art. 26 + gastos financiables + art. 39). |
| RO-2 | Motor de reglas deterministas T1–T8, configurable por régimen (Res. 30/2015 o Res. 2/2026) y por año (plazos graduales). |
| RO-3 | Semáforo de riesgo por rendición, con explicación de cada hallazgo y artículo de referencia. |
| RO-4 | Checklist de evidencia de actividades por tipo de proyecto, editable por el municipio. |
| RO-5 | Registro de observaciones con clasificación T1–T11 sugerida por IA y corregible. |
| RO-6 | Plazo de respuesta a observaciones con alertas y borrador de respuesta; nunca se envía sin una persona. |
| RO-7 | Biblioteca de observaciones por otorgante y fondo, que crea reglas o checklist nuevos. |
| RO-8 | Detección de documentos duplicados entre convenios y meses (RUT emisor + folio + monto). |
| RO-9 | Seguimiento a receptores privados intermedios (corporaciones, fundaciones, organizaciones) con sus propios vencimientos. |
| RO-10 | Indicadores de mejora: tasa de observación, días para subsanar, monto restituido, observaciones repetidas. |

### 2.6 Cómo se demuestra en la tesis (sin datos internos)

| Pregunta | Datos | Método |
| --- | --- | --- |
| ¿Qué tipos de observación son más frecuentes? | Informes finales públicos de la Contraloría y entrevistas con consentimiento | Clasificar hallazgos en T1–T11; medir qué parte se podría prevenir con reglas |
| ¿Las reglas detectan los errores? | **Expedientes sintéticos** con errores sembrados (fechas, ítems, duplicados, cuadratura, firmas) | Precisión y exhaustividad por tipo |
| ¿La IA extrae bien el convenio y clasifica observaciones? | Convenios públicos (H1) y observaciones de ejemplo, redactadas o anonimizadas con consentimiento | Exactitud de campos y de clasificación contra un etiquetado manual |
| ¿Se puede predecir qué proyecto será observado? (H15) | INFOSISREC + Censo + SINIM | Modelo con datos separados por régimen y por año; comparar con una regla simple |

**Regla de oro (sin cambios):** nada de esto usa datos, cuentas ni equipos de la Municipalidad de Coquimbo de la práctica.

---

## Pendientes

1. **Personal municipal por comuna** (SINIM: planta, contrata y profesionales) para probar la hipótesis de capacidad.
2. **Informes finales de la Contraloría** sobre convenios municipales en la región (portal de transparencia de la CGR), para medir la frecuencia de T1–T11.
3. Verificar si SISREC o INFOSISREC publican el **motivo** de la observación o solo el monto.
4. **Formatos obligatorios de la CGR** para los informes (art. 24 n° 2, contraloria.cl), para las reglas T5 y T6.
5. Agregar a la guía de entrevista: "¿Cuáles son las 3 observaciones que más se repiten y quién las corrige?".
