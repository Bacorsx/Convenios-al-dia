# Hallazgos de Contraloría (informes leídos) e infraestructura municipal

Fecha: 16 de diciembre de 2026. Continúa [informes-cgr-residencia-datos-ia-y-verificaciones.md](informes-cgr-residencia-datos-ia-y-verificaciones.md).

Este documento tiene dos partes:

1. Qué dicen los 5 informes de Contraloría, ya leídos completos.
2. Cómo cambia el diseño si los municipios tienen equipos de oficina promedio, centros de informática al mínimo con equipos obsoletos, o ningún centro de informática en las comunas rurales.

---

## Parte 1. Lo que dicen los informes de Contraloría

### Fuente

- Se descargaron con autorización del usuario desde el portal de la Contraloría el 16-12-2026.
- Son versiones públicas, con datos personales tapados ("_Censurado").
- Quedaron en la carpeta Descargas del usuario. Para leerlos se copiaron a una carpeta temporal y se extrajo su texto.
- **Regla "sin culpas":** aquí se describen **tipos de falla**. No se nombra a personas ni a entidades privadas.

| Informe | Entidad | Período | Tipo |
| --- | --- | --- | --- |
| IF 743/2023 (consolidado, ene-2025) | Gobierno Regional de Coquimbo | 2021 a junio 2023 | Auditoría de transferencias **sin concurso a entidades privadas** |
| IF 968/2024 (jul-2025) | Gobierno Regional de Coquimbo | Enero a septiembre 2024 | Auditoría de gastos, **estado de las transferencias** y uso de recursos |
| IF 622/2026 (oct-2026) | Municipalidad de Salamanca | 2024–2025 | Investigación especial: financiamiento de un club de fútbol |
| IF 620/2026 (oct-2026) | Municipalidad de Illapel | 2024–2025 | Investigación especial: financiamiento de un equipo de básquetbol |
| IF 428/2026 (sep-2026) | Municipalidad de Combarbalá | Obra en curso | Inspección de una obra **financiada por el Gobierno Regional** (más de $5.744 millones) |

### 1.1 Hallazgos de cada informe, clasificados con la taxonomía T1–T13

**IF 743/2023: el Gobierno Regional transfiere a privados.** La Contraloría observó rendiciones que **el Gobierno Regional ya había aprobado**.

| Hallazgo | Monto | Tipo |
| --- | ---: | --- |
| Factura cargada a "imprevistos" por un concepto que no estaba en el proyecto postulado | $10,0 millones | **T3** (fuera de ítem) |
| Beneficiarios de cirugías que no estaban en la lista de espera oficial del Servicio de Salud | $84,1 millones | **T9 / T10** (actividad no acreditada o no pertinente) |
| 8 convenios casi iguales con una misma entidad, firmados por separado (fraccionamiento), sin toma de razón | $1.418 millones | **Nuevo T14** (fraccionamiento de convenios) |
| Facturas de una empresa relacionada con la propia entidad receptora, respaldadas **solo con la factura**, sin contrato ni evidencia del servicio | $129,5 millones | **T4 + T9** |
| Gastos (traslados, almuerzos, materiales) sin detalle de usuarios ni del objeto de la compra | $24,2 millones | **T9** |
| Subcontratación de un servicio sin respaldo de las actividades (asistencia, informes) | $60,0 millones | **T9** |
| Gastos **sin documentación de respaldo** | $206,5 millones | **T4** |
| Gastos del funcionamiento propio de la entidad (asesoría legal, honorarios directivos) | $19,1 millones | **T10** |
| Trabajadores pagados sin acreditar que trabajaron en el convenio | $30,6 millones | **T9** |

Hallazgos de control del mismo informe:

- Falta de procedimiento para elegir entidades.
- Falta de cauciones (garantías).
- Falta de declaración de conflicto de interés.
- Control de rendiciones en planillas Excel. Esta observación se levantó porque existía un sistema propio, pero la Contraloría recordó que el **oficio circular N° 20 de 2023 de Hacienda obliga a usar SISREC**.

**IF 968/2024: el estado de las transferencias del Gobierno Regional (septiembre de 2024).**

- **$7.968 millones en "anticipos a rendir cuenta"** y **$30.351 millones en "deudores por transferencias reintegrables"**.
- La planilla de respaldo que entregó Finanzas **solo explicaba el 26,4% y el 7,0%** de esos saldos.
- La planilla era un Excel con tablas dinámicas: permitía consultar por RUT, pero **no calcular la antigüedad de cada deuda de forma masiva**.
- En una cuenta, el **93,1%** del saldo venía de 2010–2019. En la de transferencias culturales a privados, el **48%** era de 2010–2022.
- **No había un método** para clasificar deudas de dudosa recuperación.
- La cobranza consistía en correos y reuniones, después **tres oficios (a los 60, 90 y 120 días)** y, al final, el área jurídica.

**IF 622/2026 (Salamanca) y IF 620/2026 (Illapel).** Son fondos municipales propios, no transferencias, pero las fallas son las mismas:

| Hallazgo | Monto | Tipo |
| --- | ---: | --- |
| Honorarios ("monitores", "mantención", etc.) sin evidencia de que se prestó el servicio al municipio (Salamanca) | $259,7 millones | **T9** |
| Gastos sin relación con funciones municipales: vivienda, alimentación, hotelería, buses (Salamanca) | $106,3 millones | **T10** |
| Programa ejecutado **sin aprobación formal** y regularizado después con decretos retroactivos (Illapel) | gastos de $53,7 millones (2024) y $73,7 millones (2025) | **T2** (gasto antes del acto que lo autoriza) |
| **Informes de actividades homogéneos:** varios prestadores entregaron el mismo texto, repetido mes a mes, como respaldo para cobrar (Illapel) | — | **T9**, detectable con comparación de textos |
| Objetivo declarado (talleres comunitarios) distinto del gasto real (un equipo deportivo) (Illapel) | — | **T10** |

**IF 428/2026: obra de Combarbalá financiada por el Gobierno Regional.**

- 4 modificaciones de contrato, con **+450 días (75% del plazo original)** sin un análisis técnico que los justifique.
- Cambio de material sin la aprobación del proyectista.
- El libro de obras no registra la recepción de los sellos de fundación.
- No se demuestra que el acero instalado sea el mismo que se ensayó y certificó.
- Clasificación: **T9 en obras**. La evidencia que falta es técnica: libro de obras, certificados y respaldo de las modificaciones.

### 1.2 Qué cambia en el diseño

1. **Corrección importante a la hipótesis anterior.** Antes se supuso que las reglas simples (T1–T8) prevenían la mayoría de las observaciones. En estas fiscalizaciones, **el monto se concentra en T9 (actividad no acreditada), T4 (sin respaldo) y T10 (gasto no pertinente)**. Esos tipos necesitan **evidencia y criterio**, no solo reglas.
   - **Sesgo a tener en cuenta:** son auditorías profundas de casos elegidos, la mayoría con privados. Las observaciones de rutina en SISREC pueden tener otra mezcla. **Hay que medir las dos cosas.**
2. **La factura sola no basta.** El sistema debe pedir, **por tipo de gasto**, el respaldo de la prestación: contrato, informe de actividades, lista de asistencia, bitácora o recepción conforme. Esto es el checklist de evidencia (RO-4), que pasa a ser **central**.
3. **Nuevo control:** comparar los textos de los informes de actividades entre personas y entre meses. Si son casi iguales, se marca "revisar". Se hace con comparación de textos, sin IA grande.
4. **Nuevo tipo T14, fraccionamiento de convenios:** alertar si hay varios convenios con la misma entidad, el mismo objetivo y la misma asignación. Lo prohíbe el oficio circular 20/2023 de Hacienda.
5. **Antigüedad de lo pendiente:** el mismo modelo de datos que usa el municipio permite listar **cada obligación con su fecha** y calcular su antigüedad. Es lo que le faltaba al Gobierno Regional. Esto abre un segundo usuario posible: **el otorgante**.
6. **Obras:** un checklist propio, con libro de obras, ensayos y certificados trazables, modificaciones con análisis técnico y recepciones.
7. **Cobranza escalonada:** los tres oficios a los 60, 90 y 120 días del Gobierno Regional se pueden modelar como **alertas al receptor antes** de que llegue el primer oficio.

---

## Parte 2. Infraestructura tecnológica de los municipios

### 2.1 Qué se sabe (evidencia pública)

| Fuente | Dato |
| --- | --- |
| [UDP, *policy paper* sobre oferta digital municipal (jul-2026)](https://politicaspublicas.udp.cl/cms/wp-content/uploads/2026/07/260710_UDP-Policy-Paper_Busco_1.2.pdf), índice MDOI con datos de 2022 | Ningún municipio supera 0,6 de 1; la mayoría está entre 0,25 y 0,40. **El 98%** tiene puntajes muy bajos en trámites en línea. **Los rurales tienen los puntajes más bajos**, "con menores ingresos propios y equipos técnicos reducidos". **Coquimbo** está entre las regiones bajo el nivel de la Región Metropolitana. El índice sube con la recaudación propia. |
| Estudio nacional de madurez digital de 345 municipios (2025), según [Mundo en Línea](https://mundoenlinea.cl/2025/08/27/estudio-de-madurez-digital-de-municipalidades-solo-el-19-tiene-politicas-claras-de-ciberseguridad/) y [Portal Innova](https://portalinnova.cl/municipios-avanzan-en-digitalizacion-90-permite-el-pago-del-permiso-de-circulacion-por-internet-pero-solo-19-tiene-politicas-claras-de-ciberseguridad/) | Solo **19%** tiene políticas claras de ciberseguridad. **6%** tiene documentos de transformación digital. **16%** capacitó a su personal en digitalización. |
| Informes de Contraloría leídos | Incluso el **Gobierno Regional** controla sus deudores en **Excel con tablas dinámicas**. |
| SINIM y Censo (documento anterior) | Las comunas pequeñas tienen alto presupuesto por habitante, pero muy poca gente. Depender del Fondo Común Municipal limita invertir en tecnología. |

**Lo que dice el usuario, que está en terreno:**

- Equipos de oficina promedio.
- Centros de informática al mínimo, con equipos obsoletos.
- Ningún centro de informática en las comunas rurales, por el costo.

Coincide con la evidencia pública. **Hay que verificarlo en entrevistas** con preguntas simples: equipos, sistema operativo, navegador, velocidad de internet, escáner y quién da soporte.

### 2.2 Qué invalida esto del diseño anterior

| Supuesto anterior | Problema | Corrección |
| --- | --- | --- |
| "Opción de instalación local en el municipio" (RD-3) | Un municipio rural **no tiene dónde ni quién** mantener un servidor | Queda **solo para municipios grandes** con centro de informática (por ejemplo, Coquimbo y La Serena). Para el resto, servicio central |
| "Modelo abierto en servidores en Chile" | Si se entiende como "en cada municipio", es inviable: un modelo de IA necesita una GPU que ningún municipio tiene | La IA corre **centralizada**, en un servicio compartido en Chile, nunca en el municipio |
| Conectores con ERP y expediente electrónico | Muchos no tienen ERP moderno ni informático que configure la integración | Los conectores son **opcionales**. El modo base funciona solo con el navegador |
| Revisar fotos y PDF en el equipo del usuario | Equipos lentos | Todo el análisis pesado se hace **en el servidor** |

### 2.3 Nueva arquitectura: "el municipio solo necesita un navegador"

```
  MUNICIPIO (lo que ya tiene)                     SERVICIO CENTRAL EN CHILE (compartido)
 ┌──────────────────────────────┐                ┌──────────────────────────────────────┐
 │ PC de oficina común          │                │ Aplicación web (un espacio separado  │
 │  + navegador                 │  internet      │ por municipio)                       │
 │ Celular para fotos y         │ ─────────────▶ │ Base de datos y documentos           │
 │ escaneo                      │  liviano,      │ Reglas T1–T14                        │
 │ (opcional) escáner de la     │  reanudable    │ OCR + IA abierta (en lotes)          │
 │ multifuncional               │                │ ML de riesgo, cruces con SII y       │
 │ Sin servidor, sin GPU,       │                │ Mercado Público, respaldos en        │
 │ sin instalar nada            │                │ 2 sitios en Chile                    │
 └──────────────────────────────┘                └──────────────────────────────────────┘
                                                   Lo puede operar el proveedor o, como
                                                   servicio regional, el Gobierno Regional
```

**Principios:**

1. **Nada que instalar ni mantener en el municipio.** Solo un navegador común. Las actualizaciones, los respaldos y la seguridad los administra el servicio central.
2. **Interfaz liviana:**
   - páginas simples y de poco peso;
   - funciona en equipos antiguos y navegadores de unos años de antigüedad;
   - funciona con conexiones lentas;
   - sin animaciones pesadas.
3. **Subida de archivos tolerante a cortes:**
   - los archivos se suben por partes;
   - si se corta la conexión, se retoma donde quedó;
   - las fotos se achican en el celular, pero **antes se guardan su fecha, GPS y una huella del original**, para las verificaciones de evidencia.
4. **Celular como escáner y como cámara de terreno:**
   - modo que funciona **sin conexión** en terreno, por ejemplo en una obra rural sin señal;
   - se sincroniza al volver a la oficina.
5. **La IA trabaja en lotes, no en tiempo real:**
   - leer un convenio se hace **una vez** y puede esperar unos minutos o hasta la noche;
   - así una sola GPU compartida (o incluso un procesador común con un modelo pequeño, **a verificar con pruebas**) atiende a muchos municipios;
   - esto baja mucho el costo.
6. **Sirve para el modo papel (N0):** el municipio imprime el checklist, fotografía la carpeta con el celular y el servidor hace todo el trabajo pesado.
7. **La seguridad viene incluida**, porque el 81% de los municipios no tiene política de ciberseguridad:
   - segundo factor de acceso;
   - roles;
   - registro de cada acción;
   - cifrado.
8. **Soporte sin depender de informática:**
   - ayuda dentro de la aplicación;
   - videos cortos;
   - mesa de ayuda del proveedor.
   - El usuario es Finanzas o SECPLAN, **no** informática.

### 2.4 Quién opera el servicio central (opciones)

| Opción | Ventaja | Riesgo |
| --- | --- | --- |
| **A. El proveedor como servicio (SaaS) en una nube en Chile** | Simple para el municipio; costo compartido | El municipio depende del proveedor; hay que licitar o contratar por convenio marco |
| **B. Servicio regional del Gobierno Regional para sus 15 comunas** | Calza con la "articulación regional" que propone la UDP. El Gobierno Regional además es el **principal otorgante**: ve el estado de sus propias transferencias (lo que le faltaba según el IF 968/2024) | Decisión política. Ojo: el otorgante no debe ver lo que el municipio aún no ha enviado |
| **C. Instalación propia (solo municipios grandes)** | Control total | Solo viable con centro de informática |

**Para la tesis:** se diseña para **A**, con **B como escenario de despliegue** y **C como opción** para grandes. No requiere contactar al Gobierno Regional ahora: es un análisis de opciones.

### 2.5 Costo para municipios sin presupuesto (para validar después)

- Precio escalonado según el **grupo SUBDERE**: los grupos 4 y 5 pagan menos.
- Posibles fuentes de financiamiento: fondos de modernización municipal (SIFIM o FIGEM) o un acuerdo regional (opción B).
- **Argumento:** una sola rendición restituida o un bloqueo de fondos cuesta más que la herramienta. Este punto es **hipótesis comercial**: no se presenta a municipios durante la práctica.

### 2.6 Cómo se prueba en la tesis (requisito no funcional medible)

| Prueba | Meta propuesta |
| --- | --- |
| Equipo de prueba de **gama baja** (por ejemplo, 4 GB de RAM, procesador de varios años, navegador actualizado) | Todas las pantallas cargan y son usables |
| **Conexión lenta simulada** con las herramientas del navegador (perfil 3G o similar) | Una página carga en pocos segundos y la subida de un PDF de 5 MB se retoma tras un corte |
| Peso de cada página | Bajo, a definir (por ejemplo, menos de 1 MB sin contar documentos) |
| **Modo sin conexión** en el celular | Se capturan fotos con metadatos sin señal y se sincronizan después |
| **IA en lotes** en un equipo sin GPU (modelo pequeño) | Medir cuánto tarda leer un convenio. Si se demora horas, el lote nocturno se justifica; si es inviable, se necesita GPU central |

---

## 3. Requisitos nuevos o modificados

| Código | Requisito |
| --- | --- |
| RO-4 (sube de prioridad) | Checklist de **respaldo de la prestación** por tipo de gasto (honorarios, servicios, compras, obras, actividades con beneficiarios). La factura sola no basta. |
| RV-6 | Comparación de textos entre informes de actividades (entre personas y entre meses), con alerta "revisar". |
| RV-7 | Detección de **fraccionamiento de convenios (T14)**: misma entidad, mismo objetivo, misma asignación. |
| RV-8 | Antigüedad por obligación (cada convenio, cuota y rendición), con alertas escalonadas antes de los oficios del otorgante. |
| RV-9 | Checklist de obras: libro de obras, ensayos y certificados trazables, modificaciones con análisis técnico, recepciones. |
| RD-3 (modificado) | Instalación propia **solo** para municipios con centro de informática. El resto, servicio central en Chile. |
| RI-1 | El municipio solo necesita un navegador común y un celular. Nada que instalar ni mantener. |
| RI-2 | Interfaz liviana, usable en equipos de gama baja y con conexión lenta (metas de la sección 2.6). |
| RI-3 | Subida reanudable; fotos achicadas en el celular conservando metadatos y huella del original. |
| RI-4 | Captura sin conexión en terreno y sincronización posterior. |
| RI-5 | Procesamiento de IA y OCR en lotes, centralizado y compartido. |
| RI-6 | Seguridad incluida por defecto (segundo factor, roles, registro, cifrado), sin depender del municipio. |

---

## 4. Cómo seguir (orden recomendado)

1. **Validar la infraestructura en entrevistas** con 3 preguntas: equipos y navegador, velocidad de internet, y quién da soporte. Agregarlas a la guía de entrevista.
2. **Medir la mezcla real de observaciones de rutina** (no solo de auditorías): en entrevistas y, cuando se autorice, en INFOSISREC, viendo qué parte son T1–T8 y qué parte T9 y T10.
3. **Prototipo liviano primero:** la tesis debe mostrar que funciona en un equipo de gama baja con conexión lenta. Es un resultado medible y distinto de lo que hay en el mercado.
4. **Prueba de la IA sin GPU** en un equipo modesto, para decidir entre lote nocturno y GPU central.
5. Después: guía de entrevista y consentimiento, definición formal de la versión 4 y actualización del diseño (v5).

## 5. Pendientes

- La conectividad por comuna (SUBTEL) no se pudo extraer: el informe regional revisado trata de colegios conectados, no de municipios. Hay que buscar otra fuente o preguntarlo en entrevistas.
- No se pudo leer el estudio nacional de madurez digital de 2025 (el PDF devuelve error 403).
- Confirmar si **FirmaGob** (firma electrónica avanzada del Estado) está disponible para funcionarios municipales. Así no habría que comprar tokens de firma.
