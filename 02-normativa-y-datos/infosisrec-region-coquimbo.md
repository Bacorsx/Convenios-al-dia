# INFOSISREC: revisión del portal y datos de la Región de Coquimbo

Fecha: 15 de diciembre de 2026. Revisión directa del portal [INFOSISREC](https://www.rendicioncuentas.cl/info-sisrec/) de la Contraloría, con datos actualizados al **14-12-2026**. Responde las verificaciones 1 y 2 de [perdida-fondos-transferencias-problema-pagable.md](../00-origen/perdida-fondos-transferencias-problema-pagable.md).

## 1. Qué es y qué permite

| Aspecto | Hallazgo |
| --- | --- |
| Cobertura | Transferencias de los subtítulos 24 (corrientes) y 33 (de capital) registradas en SISREC desde 2023. **No incluye** las rendiciones hechas en sistemas propios de otorgantes homologados por la Contraloría |
| Totales nacionales 2023–2026 | Asignado **$24,30 billones**; transferido **$20,86 billones**; rendido **$17,83 billones**; 114.871 proyectos; 952 ejecutores públicos y 9.599 privados |
| **Normativa** | **La Resolución N° 2/2026 rige desde el 1 de julio de 2026 y deroga la Resolución N° 30/2015.** Las transferencias anteriores a esa fecha siguen con la Res. 30; la ficha de cada proyecto indica cuál aplica. *Falta verificar si la Res. 2/2026 mantiene el bloqueo de fondos nuevos con rendiciones pendientes* |
| Búsqueda | Simple y avanzada: por proyecto, estado, otorgante, ejecutor, RUT, código, año, región, comuna y fechas. Tiene botón **Exportar** (no se usó: descargar requiere su autorización) |
| Mapa | Por región y comuna, con métricas: asignado, transferido, rendido, **aprobado, observado, en revisión**, público y privado. Los filtros quedan en la URL (p. ej., `mapa?region=4&metrica=observado`) |
| **Ficha de cada proyecto** | Código SISREC y código externo (p. ej., BIP), programa, estado (ejecución, en cierre, cerrado), **fechas de inicio y fin**, **fecha máxima de rendición**, otorgante, ejecutor, montos **asignado, transferido, rendido, aprobado, reintegrado**, % aprobado / por aprobar / por rendir, transferencias por mes y **rendido por tipo de gasto**, norma aplicable |
| Licencia | El sitio declara **Licencia Apache 2.0** (licencia de software; **no queda claro si cubre los datos**). La búsqueda tiene **reCAPTCHA**: no se debe automatizar la extracción masiva. Para la tesis conviene pedir los datos por la vía oficial (datos abiertos o Ley de Transparencia) |

## 2. Región de Coquimbo: transferencias por comuna (2023–2026)

La comuna corresponde a la **entidad ejecutora** (pública o privada), no al otorgante. Montos en millones de pesos.

| Comuna | Proyectos | Asignado | Transferido | Rendido | **Por rendir** (transf. − rend.) | % rendido | Observado | % observado / rendido |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Coquimbo | 962 | 199.317 | 169.705 | 129.079 | **40.626** | 76,1 % | 10.466 | 8,1 % |
| La Serena | 1.160 | 181.874 | 166.150 | 127.286 | **38.864** | 76,6 % | 13.140 | 10,3 % |
| Ovalle | 777 | 67.788 | 64.101 | 53.998 | 10.103 | 84,2 % | 1.065 | 2,0 % |
| Monte Patria | 456 | 29.001 | 24.348 | 18.555 | 5.793 | 76,2 % | 569 | 3,1 % |
| Salamanca | 465 | 24.722 | 14.678 | 9.504 | 5.174 | **64,7 %** | 912 | 9,6 % |
| Vicuña | 470 | 14.574 | 13.257 | 9.315 | 3.942 | 70,3 % | 439 | 4,7 % |
| Illapel | 451 | 24.359 | 22.065 | 18.554 | 3.511 | 84,1 % | 253 | 1,4 % |
| Los Vilos | 436 | 13.794 | 11.115 | 7.681 | 3.434 | 69,1 % | 591 | 7,7 % |
| Combarbalá | 405 | 11.809 | 10.437 | 7.399 | 3.038 | 70,9 % | 518 | 7,0 % |
| Canela | 335 | 11.738 | 10.947 | 8.166 | 2.781 | 74,6 % | 445 | 5,4 % |
| Paihuano | 283 | 7.681 | 7.363 | 4.760 | 2.603 | **64,6 %** | 476 | 10,0 % |
| Punitaqui | 325 | 10.993 | 10.559 | 8.083 | 2.476 | 76,6 % | 438 | 5,4 % |
| La Higuera | 228 | 7.569 | 6.353 | 4.317 | 2.036 | 68,0 % | 702 | **16,3 %** |
| Andacollo | 181 | 5.226 | 4.582 | 2.809 | 1.773 | **61,3 %** | 95 | 3,4 % |
| Río Hurtado | 271 | 7.976 | 7.499 | 5.730 | 1.769 | 76,4 % | 731 | **12,8 %** |
| **Total región** | **7.205** | **618.430** | **543.167** | **415.243** | **127.924** | **76,4 %** | **30.849** | **7,4 %** |

Fuente: [INFOSISREC, mapa Región de Coquimbo](https://www.rendicioncuentas.cl/info-sisrec/mapa?region=4), métricas asignado, transferido, rendido y observado, años 2023–2026, consultado el 15-12-2026. Cálculos propios.

### Cómo leer la tabla (sin culpas)

- **"Por rendir" no es dinero perdido ni irregular.** Incluye proyectos **en ejecución** que todavía no deben rendir. Es el **volumen que hay que gestionar**: **$127.924 millones** en la región.
- **"Observado"** es lo rendido que la entidad otorgante objetó y que debe corregirse: **$30.849 millones** (7,4 % de lo rendido). Cada observación es **trabajo extra y fondos que se demoran**.
- Las cifras por comuna mezclan **municipios, servicios y entidades privadas** con domicilio en la comuna (por eso La Serena y Coquimbo concentran todo). Para analizar solo municipios, hay que filtrar por ejecutor.

## 3. Ejemplo: Municipalidad de Andacollo como ejecutor

- **76 proyectos** con la Municipalidad como ejecutora (de 181 en la comuna).
- **Otorgantes variados:** SUBDERE (PMB, PMU, saneamiento), GORE de Coquimbo (FNDR, escasez hídrica, empleabilidad, riesgo de desastres), SENAMA, INDAP (PRODESAL), SENCE, SEREMI de Desarrollo Social, Subsecretaría de la Niñez.
- **Ejemplo de ficha** (proyecto 19690-2023, transferencia del GORE por escasez hídrica): asignado y transferido $220.165.000; rendido 93,8 %; **aprobado 85,0 %**, **por aprobar 8,8 %**, **por rendir 6,2 %**; ejecución hasta el 30-06-2026; **fecha máxima de rendición: 31-12-2026**; reintegrado $0; norma: Res. 30.

**Lectura:** un municipio chico gestiona **decenas de convenios simultáneos con más de siete otorgantes**, cada uno con sus fechas, normas y estados. Es exactamente el caso de uso de **"Convenios al día"**: calendario de vencimientos, saldo por rendir y seguimiento de lo observado.

## 4. Qué confirma y qué cambia

| Hipótesis | Resultado |
| --- | --- |
| Hay un volumen grande de fondos que gestionar | ✅ **$543.167 millones** transferidos en la región; **$127.924 millones** por rendir |
| Hay fricción en la rendición | ✅ **$30.849 millones observados**; algunas comunas chicas con 13–16 % de lo rendido observado |
| Los municipios chicos manejan muchos convenios | ✅ Andacollo: 76 proyectos, más de 7 otorgantes |
| Existen datos públicos para la tesis | ✅ **Sí, y con etiquetas:** fechas, fecha máxima de rendición, aprobado, observado, reintegrado por proyecto |
| Pérdida concreta de fondos | ⚠️ Campo **"reintegrado"** existe por proyecto; **falta sumar** cuánto se reintegró en la región |
| El bloqueo de fondos sigue vigente | ⚠️ La Res. 30/2015 fue **derogada** por la Res. 2/2026 desde el 01-07-2026; **verificar** si mantiene la regla |
| La Contraloría puede cubrir esto gratis | ⚠️ **Sí, en parte:** INFOSISREC ya muestra estados y montos. **No** ofrece al municipio un calendario de vencimientos, alertas, lectura de convenios ni preparación de rendiciones |

## 5. Efecto en la tesis

**Nueva variable objetivo con datos públicos (H15, propuesta):**

> A partir de las características del convenio (otorgante, programa, tipo de ejecutor, monto, plazo, tipo de gasto, norma aplicable) y del historial del ejecutor, predecir si una rendición será **observada** o quedará **pendiente después de la fecha máxima de rendición**.

- **Ventajas:**
  - etiquetas públicas;
  - más de 114 mil proyectos;
  - incluye a todos los ejecutores;
  - no depende de GEO-CGR (que prohíbe el uso comercial).
- **Condición:** obtener los datos por una vía permitida (exportación oficial con autorización, datos abiertos o solicitud por transparencia) y confirmar la licencia de uso.
- Se complementa con **H1** (lectura del convenio: plazos y documentos exigidos) y **H6** (riesgo de la obra financiada).

## 6. Pendientes

1. **Resolución N° 2/2026:** ¿mantiene el bloqueo de nuevos fondos con rendiciones pendientes? ¿Cambia plazos?
2. **Licencia de los datos** de INFOSISREC y existencia de datos abiertos o API.
3. **Descargar con "Exportar"** los proyectos de los municipios de la región. **Requiere su autorización** (descarga de archivo desde rendicioncuentas.cl).
4. Sumar el **monto reintegrado** y las rendiciones **vencidas** (fecha máxima ya pasada y saldo por rendir) por municipio.
5. Filtrar solo **ejecutores municipales** para separar a los municipios de los servicios y las entidades privadas.
