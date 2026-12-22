# "Convenios al día": mercado, acceso a la información, tiempos, bloqueos y la práctica profesional

Fecha: 15 de diciembre de 2026. Analiza la propuesta (ver [evaluacion-externa-convenios-al-dia.md](../01-idea/evaluacion-externa-convenios-al-dia.md) e [infosisrec-region-coquimbo.md](../02-normativa-y-datos/infosisrec-region-coquimbo.md)) antes de las entrevistas de validación. Incluye la viabilidad de reunir más información haciendo la **práctica en un área de informática**.

## 1. Productos existentes en Chile

| Producto | Qué hace | Relación con "Convenios al día" | Fuente |
| --- | --- | --- | --- |
| **ERP municipales privados**: CAS Chile (el mayor proveedor de sistemas de información municipales según la Encuesta TIC 2018 del SINIM), SMC, Insico, otros | Contabilidad, presupuesto, tesorería, rentas, personal | **No leen convenios ni gestionan rendiciones.** Riesgo: que agreguen un módulo; oportunidad: **alianza o integración** | [Encuesta TIC 2018, SINIM](https://www.sinim.gov.cl/archivos/home/649/Resultados_Encuesta_TIC_2018.pdf) (dato antiguo; verificar cuotas actuales) |
| **SGM de SUBDERE** (gratuito) | ERP web: contabilidad, presupuesto y tesorería; escalamiento nacional en 2027 | No gestiona convenios. Puede desplazar a los ERP privados: conviene integrarse con él | [ACHM, SGM](https://www.achm.cl/wp-content/uploads/2025/12/Sistema-de-Gestion-Municipal-Web-Subdere.pdf) |
| **SISREC / INFOSISREC** (Contraloría, gratuito) | Canal oficial de rendición; portal público con el estado de cada proyecto | **Es el destino, no la competencia.** No ofrece calendario, alertas, lectura de convenios ni preparación previa | [INFOSISREC](https://www.rendicioncuentas.cl/info-sisrec/) |
| SUBDERE en Línea, BIP, Mercado Público | Postulación de proyectos, evaluación social, compras | Fuentes de datos | — |
| Herramientas genéricas (Excel, Google Workspace, Trello, Notion) | Seguimiento informal en la SECPLAN | **El sustituto real.** No avisan, no leen convenios y se pierden con la rotación | — |
| **Software específico de gestión de convenios para municipios** | — | **No se encontró ninguno** en Chile (búsqueda no concluyente; revisar Mercado Público y ecosistemas CORFO / Start-Up Chile) | Búsqueda propia |

**Lectura:** hay un **espacio libre** entre el ERP (contabilidad) y SISREC (rendición). Que no exista un producto puede significar **oportunidad** o **que nadie lo pide**. Eso lo deciden la validación y la práctica (§6).

## 2. Información disponible y restricciones de acceso

| Fuente | Qué aporta | Acceso | Restricciones | Uso para la tesis | Uso comercial |
| --- | --- | --- | --- | --- | --- |
| **INFOSISREC** | 114.871 proyectos: fechas, fecha máxima de rendición, montos asignado, transferido, rendido, aprobado, observado y reintegrado | Portal con búsqueda, mapa y botón "Exportar" | **reCAPTCHA** (no automatizar); **licencia de los datos no clara** | ✅ Con descarga por "Exportar" o solicitud formal | ⚠️ Confirmar licencia |
| **OCDS de ChileCompra** | Licitaciones, adjudicaciones, contratos | **Descarga masiva** en [datos-abiertos.chilecompra.cl](https://datos-abiertos.chilecompra.cl/descargas/procesos-ocds) | **CC0** | ✅ | ✅ |
| **API de Mercado Público** | Datos en línea de licitaciones, órdenes de compra, organismos y proveedores | **Ticket con ClaveÚnica**; controles contra robots desde dic. 2025; nueva API de Compra Ágil (beta, mayo 2026); licitación de un nuevo portal API en 2026 | Límites de uso no publicados | ✅ | ✅ con ticket ([ChileCompra API](https://www.chilecompra.cl/api/)) |
| **GEO-CGR (SISGEOB)** | Obras: término anticipado, paralización, avance | API pública | **Prohíbe el uso comercial** | ✅ Solo académico | ❌ |
| **Convenios en transparencia activa** (actos con efectos sobre terceros) | PDF de convenios y decretos que los aprueban (p. ej., [Villa Alegre](https://villalegre.cl/transparencia/2025/07.%20ACTOS%20Y%20RESOLUCIONES%20CON%20EFECTOS%20SOBRE%20TERCEROS%20/CONVENIOS%20/N%c2%ba%202002%20JURIDICO%20APRUEBA%20CONVENIO%20EJECUTAR%20EL%20SEGUNDO%20COMPONENTE%20DEL%20PROGRAMA%20SISTEMA%20NACIONAL%20DE%20SEGURIDAD%20MUNICIPAL%202025.pdf)) | Sitio de transparencia de cada municipio | Formato y calidad variables; **50 organismos municipales sin página de transparencia** ([CPLT](https://www.diarioconstitucional.cl/2026/04/28/cplt-detecta-50-entidades-municipales-sin-pagina-de-transparencia-y-otras-con-fallas-principalmente-en-publicacion-de-escala-de-sueldos-contratos-y-presupuesto/)); contienen nombres y RUT de personas | ✅ **Muestra para H1** | ✅ (documentos públicos; anonimizar datos personales) |
| SINIM, EBC, BIP, Censo | Contexto comunal | Público | — | ✅ | ✅ |
| **Solicitudes por Ley 20.285** | Datos que no están publicados (planillas de seguimiento, reintegros) | Solicitud formal | Plazo legal y posibles denegaciones (§3) | ✅ | ✅ |
| **Datos internos del municipio** (ERP, planillas de la SECPLAN, correos, tiempos) | El proceso real y su costo | **Solo con autorización** (práctica o convenio) | Deber de reserva; datos personales; propiedad intelectual (§6) | ✅ Con convenio | ❌ Sin contrato |

**Datos personales:** la **Ley 21.719** de protección de datos endurece las reglas para el sector público (*verificar la fecha exacta de entrada en vigencia*). Los convenios y rendiciones contienen nombres, RUT y, a veces, beneficiarios: **anonimizar** antes de entrenar modelos o mostrar demos.

## 3. Tiempos de respuesta y calendarios que condicionan el proyecto

| Proceso | Tiempo | Efecto |
| --- | --- | --- |
| **Solicitud de acceso a la información** (Ley 20.285) | **20 días hábiles**, prorrogables por 10 más; si se deniega, amparo ante el CPLT (meses; *verificar el tiempo promedio actual*) | Pedir datos por transparencia toma **1 a 2 meses** por solicitud; las solicitudes a municipios crecieron de 2.440 a más de 113 mil en 12 años ([Radio Nuevo Mundo, informe CPLT](https://radionuevomundo.cl/2026/06/cada-vez-mas-vecinos-preguntan-a-sus-municipios-informe-del-cplt-detecta-que-solicitudes-de-informacion-suben-de-2-440-a-mas-de-113-mil-en-12-anos/?print=pdf)): **las oficinas están cargadas** |
| **Compra municipal** | Compra Ágil (hasta 100 UTM): semanas. Licitación: 2 a 6 meses | El primer cliente pagado depende del monto: un piloto bajo 100 UTM es lo más rápido |
| **Presupuesto municipal** | Se discute en octubre–diciembre para el año siguiente | Una licencia anual se negocia **en el segundo semestre** para el año siguiente |
| **Fondo de Modernización Municipal (SUBDERE)** | Convocatoria anual (la 2026 cerró el 20-11-2026) | **Ventana: la convocatoria 2027** |
| **Ciclo político** | Elecciones municipales en **octubre de 2028**; instalación el 6-12-2028 | Ventana de venta: **2027 y el primer semestre de 2028**. Del segundo semestre de 2028 hasta 2029 se congela por campaña y cambio de autoridades |
| **Normativa de rendición** | Res. N° 2/2026 vigente desde el 01-07-2026 (convive con la Res. 30 para transferencias anteriores) | **Momento favorable:** los equipos están aprendiendo una norma nueva. *Pendiente: si mantiene el bloqueo de fondos; un extracto menciona la exigencia de restitución en rendiciones con más de dos años de atraso* ([Diario Oficial](https://www.sinim.gov.cl/archivos/home/680/Diario_Oficial_Norma_CGR.pdf)) |
| **Ritmo de trabajo de la SECPLAN** | Picos al cierre del año presupuestario (noviembre–diciembre) y en postulaciones a fondos | Evitar entrevistas o pilotos en esos meses |

## 4. Bloqueos políticos e institucionales

| Actor | Por qué podría bloquear | Mitigación |
| --- | --- | --- |
| **Alcalde** | Un registro ordenado de convenios atrasados expone su gestión (aún más después del Caso Convenios) | Herramienta **interna**; mensaje "no pierda fondos"; sin publicación por defecto |
| **Concejo** | Puede pedir acceso para fiscalizar | Las vistas las define el municipio |
| **Funcionarios de SECPLAN y DAF** | Temor a control y a más trabajo; "otra plataforma más" | Demostrar que **ahorra tiempo**; nada de evaluación de personas |
| **Asociaciones de funcionarios** | Percepción de vigilancia o reemplazo | Involucrarlas; registro de auditoría solo para Control |
| **Proveedor del ERP** (p. ej., CAS Chile) | Puede negar exportaciones o ver competencia | Usar exportaciones estándar; ofrecer **alianza** (canal de venta) |
| **Contraloría** | Puede agregar alertas a SISREC/INFOSISREC | Complementar, no duplicar; usar el formato oficial |
| **SUBDERE** | Puede incorporar algo similar al SGM | Integración; núcleo abierto |
| **GORE** | Le interesa como otorgante (cobrar rendiciones), pero un GORE de otro color político que el municipio puede generar desconfianza ("el GORE nos vigila") | Ofrecerlo como **apoyo** a las comunas, no como control del GORE; la información del municipio es del municipio |
| **Encargado de informática municipal** | Sistema nuevo = más superficie de ataque y obligaciones de la Ley 21.663 | Seguridad desde el diseño; poco o ningún acceso a sistemas internos en el MVP |

**Factor de contexto que juega a favor y en contra:** el **Caso Convenios** volvió el tema políticamente sensible. Aumenta la demanda ("no queremos aparecer en la prensa") y también el miedo ("no queremos dejar registro").

## 5. Otros factores

- **Madurez digital baja:** solo el **19 %** de los municipios tiene políticas claras de ciberseguridad ([Fundación País Digital](https://uchile.cl/u243686); estudio 2025); el índice de municipios inteligentes de la RM promedia **39,8/100** ([g5noticias](https://g5noticias.cl/2026/07/26/primer-indice-de-municipios-inteligentes-revela-que-la-sustentabilidad-ambiental-es-el-gran-desafio-para-construir-las-ciudades-del-futuro/)). SUBDERE prepara un estudio de niveles de transformación digital ([SUBDERE](https://www.subdere.gov.cl/node/84756)). **Implica:** producto web simple, sin instalación, que funcione con Excel y PDF.
- **Conectividad:** comunas rurales con caídas de antenas (ver [mercado-terreno-sin-conexion.md](../../FichaDelVecino/investigacion/mercado-terreno-sin-conexion.md)); el trabajo de la SECPLAN es de oficina, así que el impacto es menor.
- **Rotación de personal:** la memoria de los convenios se va con quien se va; argumento a favor del producto.
- **Equipos de informática pequeños:** en comunas chicas, una o dos personas; no pueden mantener integraciones.

## 6. La práctica en un área de informática: ¿sirve para reunir información?

### 6.1 Qué se ganaría

| Información | Fuente pública | **Con la práctica** |
| --- | --- | --- |
| Qué ERP usa el municipio, qué exporta y en qué formato | ❌ | ✅ |
| Cómo se gestionan hoy los convenios (planillas, correos, responsables) | ❌ | ✅ |
| Horas que toma armar una rendición y causas de observación | ❌ | ✅ (observación directa, medición de tiempos) |
| Roles y uso de SISREC dentro del municipio | Parcial | ✅ |
| Convenios completos (no solo los publicados) para probar H1 | Parcial | ✅ con autorización |
| Seguridad, infraestructura y restricciones reales de TI | ❌ | ✅ |
| **Relación de confianza** para un piloto futuro | ❌ | ✅ |

**Valor para la tesis:** la práctica entrega la **evidencia de terreno** que exige Design Science Research (problema observado, requisitos reales, evaluación con usuarios) y **reemplaza en parte las entrevistas** de validación.

### 6.2 Restricciones y riesgos

| Riesgo | Detalle | Cómo manejarlo |
| --- | --- | --- |
| **Deber de reserva** | La información interna no se puede sacar ni publicar sin autorización | **Convenio de práctica** con una cláusula de **uso académico** de datos **anonimizados o agregados**; el criterio de la Contraloría para convenios de universidades con municipios exige estipular la finalidad del uso de datos (dictamen 19652/2013, según [Diario Constitucional](https://www.diarioconstitucional.cl/2022/12/13/academicos-de-universidades-que-suscriban-convenios-de-colaboracion-con-municipalidades-para-la-formacion-de-sus-estudiantes-del-area-de-la-salud-podran-tener-acceso-a-las-fichas-clinicas-de-los-pacie/)) |
| **Datos personales** | Convenios y rendiciones con nombres, RUT y beneficiarios | Anonimizar; no copiar bases; trabajar dentro de los equipos del municipio |
| **Propiedad intelectual** | Lo que se desarrolle en la práctica podría quedar en manos del municipio | **Acordar por escrito** que la herramienta y el modelo son del estudiante (o de licencia abierta), y que el municipio recibe un entregable propio |
| **Probidad y conflicto de interés** | Vender después al mismo municipio usando lo aprendido como practicante puede cuestionarse | No ofrecer ni negociar ventas durante la práctica; declararlo; *verificar* si aplican inhabilidades de la Ley de Compras |
| **Área equivocada** | Informática no gestiona los convenios: eso lo hacen la SECPLAN y Finanzas | Pedir un **proyecto de práctica transversal** (p. ej., "inventario y calendario de convenios") que obligue a trabajar con la SECPLAN |
| **Un solo municipio** | Los hallazgos pueden no generalizar | Complementar con INFOSISREC (todas las comunas) y con entrevistas a exfuncionarios |
| **Regla del proyecto** | "No contactar municipios ni GORE hasta tener prototipo" | La práctica es un **canal académico**, no comercial. **Decisión del usuario** |
| **Duración** | No se encontró la regla de INACAP (otras instituciones: 160 a 450 horas) | **Verificar con INACAP**; 4 a 12 semanas alcanzan para observar un ciclo de rendición |

### 6.3 ¿Dónde conviene hacerla?

| Lugar | Ventajas | Desventajas | Evaluación |
| --- | --- | --- | --- |
| **Municipio grande** (Coquimbo, La Serena) | Más convenios ($166.000–170.000 millones transferidos 2023–2026) y más observado (8–10 %); equipo de informática real | Más burocracia; menos visibilidad del dolor de las comunas chicas | **Alta** |
| **Municipio mediano** (Ovalle, Illapel, Monte Patria) | Volumen relevante y equipo más accesible | — | **Alta** |
| **Municipio chico** (Andacollo, Paihuano, La Higuera) | El dolor es más agudo (61–68 % rendido; La Higuera con 16 % observado) | Informática mínima; poco que aprender de sistemas | Media |
| **GORE de Coquimbo** (informática o división de presupuesto e inversión) | Ve **a todas las comunas** como otorgante; es el **canal** de venta; datos de FNDR, FRIL y reconstrucción | Perspectiva del controlador, no del municipio | **Alta** (y estratégica) |
| SUBDERE regional o Contraloría regional | Ve el sistema completo | Más difícil de conseguir; menos cercano al comprador | Media |

### 6.4 Recomendación

**La práctica es viable y es la mejor forma de reunir información que no es pública**, con cuatro condiciones:

1. **Convenio de práctica** que autorice el uso académico de información anonimizada y deje clara la propiedad intelectual.
2. **Proyecto de práctica útil para la institución** y transversal a la SECPLAN, por ejemplo: "Inventario y calendario de convenios vigentes con alertas de vencimiento" (usa SISREC/INFOSISREC y planillas internas).
3. **Sin ventas durante la práctica.**
4. **Registro de evidencia para la tesis:** tiempos por rendición, causas de observación, documentos que faltan, formatos del ERP.

**Prioridad sugerida:** GORE de Coquimbo o un municipio grande o mediano de la región.

## 7. Resumen de viabilidad

| Dimensión | Estado | Nota |
| --- | --- | --- |
| Producto competidor directo | 🟢 No encontrado | Confirmar en Mercado Público |
| Datos para la tesis | 🟢 Suficientes | OCDS (CC0), INFOSISREC (con descarga), convenios publicados |
| Datos para el producto comercial | 🟡 Parcial | Licencia de INFOSISREC; datos internos solo con contrato |
| Tiempos de acceso | 🟡 Lentos | Transparencia 1–2 meses; compras de meses; ventana de venta 2027–2028 |
| Bloqueos políticos | 🟡 Manejables | Herramienta interna, "no pierda fondos", sin publicación |
| Riesgo de que el Estado lo haga | 🟡 Medio | Contraloría y SUBDERE activas; complementar |
| Capacidad digital del cliente | 🟠 Baja | Producto simple, web, con Excel y PDF |
| Práctica como fuente | 🟢 Muy útil | Con convenio, proyecto transversal y sin ventas |

## 8. Pendientes

1. Texto completo de la **Res. N° 2/2026**: ¿bloqueo de fondos? ¿restitución en rendiciones con más de dos años de atraso?
2. **Licencia de datos de INFOSISREC** y descarga con "Exportar" (requiere su autorización).
3. **Reglamento de práctica de INACAP:** horas, convenio, confidencialidad, propiedad intelectual.
4. Cuotas actuales de los **ERP municipales** (Encuesta TIC más reciente del SINIM; órdenes de compra en Mercado Público).
5. Fecha de vigencia de la **Ley 21.719**.
6. Revisar en Mercado Público si existen compras de **software o consultorías de gestión de convenios**.
