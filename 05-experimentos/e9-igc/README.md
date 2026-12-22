# E9 · Línea base del Índice de Gestión de Convenios (IGC-0), Región de Coquimbo

Fecha: 16 de diciembre de 2026. Es el experimento E9 de [ia-ml-kpi-especificacion.md](../../03-diseno/ia-ml-kpi-especificacion.md).

- **Datos:** INFOSISREC, con datos al 14-12-2026, leídos en pantalla sin descargar nada.
- **Cálculo:** [igc0.py](igc0.py) (Python sin librerías externas).
- **Salida completa:** [resultados.txt](resultados.txt).

> **IGC-0 es una versión preliminar.** El IGC completo (K-M7) necesita datos por proyecto: informes a tiempo, días para responder y antigüedad. Esos datos solo se obtienen con la exportación de INFOSISREC, que aún no está autorizada. IGC-0 usa solo los **totales por comuna** que el mapa público muestra.

---

## 1. Definición

La "comuna" es la del **ejecutor**: municipio, servicios públicos y entidades privadas con domicilio en ella.

| Componente | Fórmula | Período | Qué mide | Peso base |
| --- | --- | --- | --- | ---: |
| **A · Cumplimiento** | Rendido / transferido | **Solo proyectos de 2023** (cohorte madura) | ¿Se rindió lo que se recibió? | 0,4 |
| **B · Calidad** | 1 − observado / rendido | 2023–2026 | ¿Lo rendido salió sin observaciones? | 0,4 |
| **C · Resolución** | Aprobado / rendido | 2023–2026 | ¿Lo rendido ya quedó aprobado? | 0,2 |

**IGC-0 = 100 × (0,4·A + 0,4·B + 0,2·C).** Va de 0 a 100; más alto es mejor.

**Decisiones de diseño:**

- **A usa la cohorte de 2023.** En 2023–2026, muchos proyectos siguen en ejecución, y comparar rendido contra transferido castigaría a quien tiene proyectos nuevos. La cohorte de 2023 ya debería estar rendida.
- **C pesa menos** porque depende en parte del **otorgante**, que es quien revisa y aprueba, y de cuán recientes son las rendiciones.
- **Escala absoluta** (porcentajes directos), en vez de normalizar respecto del mínimo y el máximo de las 15 comunas. Así el índice se puede comparar entre años y regiones.
- **Control de consistencia:** el script verifica que aprobado + observado + en revisión = rendido en cada comuna (diferencia ≤ $3 millones por redondeo). Se cumple en las 15 comunas y en ambos períodos.

---

## 2. Resultados

| # | Comuna | Grupo SUBDERE | A cumplimiento 2023 | B calidad | C resolución | **IGC-0** | Rango de posición con pesos aleatorios (P5–P95) |
| ---: | --- | :---: | ---: | ---: | ---: | ---: | :---: |
| 1 | Illapel | 3 | 92,0 | 98,6 | 87,9 | **93,8** | 1–2 |
| 2 | **Ovalle** ★ | 3 | 92,3 | 98,0 | 82,2 | **92,6** | 2–4 |
| 3 | Monte Patria | 5 | 92,6 | 96,9 | 80,9 | **92,0** | 3–4 |
| 4 | Andacollo | 3 | 94,3 | 96,6 | 77,9 | **92,0** | 1–6 |
| 5 | Canela | 5 | 93,4 | 94,6 | 78,9 | **91,0** | 3–6 |
| 6 | Los Vilos | 4 | 91,1 | 92,3 | 78,2 | **89,0** | 6–7 |
| 7 | Vicuña | 4 | 86,2 | 95,3 | 80,5 | **88,7** | 4–11 |
| 8 | Combarbalá | 5 | 88,3 | 93,0 | 72,6 | **87,1** | 8–10 |
| 9 | **Paihuano** ★ | 4 | 89,5 | 90,0 | 75,0 | **86,8** | 7–10 |
| 10 | **Río Hurtado** ★ | 5 | 89,2 | 87,2 | 72,5 | **85,1** | 9–13 |
| 11 | La Serena | 2 | 89,3 | 89,7 | 65,1 | **84,6** | 10–13 |
| 12 | Punitaqui | 5 | 77,8 | 94,6 | 71,9 | **83,3** | 8–13 |
| 13 | **Coquimbo** ★ | 2 | 88,8 | 91,9 | 48,5 | **82,0** | 10–15 |
| 14 | Salamanca | 5 | 74,5 | 90,4 | 67,5 | **79,5** | 12–14 |
| 15 | **La Higuera** ★ | 5 | 63,1 | 83,7 | 64,7 | **71,7** | 14–15 |
| — | **Región** | — | 88,8 | 92,6 | 65,4 | **85,6** | — |

★ = comuna de la muestra de la tesis.

**Por grupo SUBDERE** (promedio, con mínimo y máximo):

| Grupo | Comunas | Promedio | Mínimo | Máximo |
| :---: | :---: | ---: | ---: | ---: |
| 2 | 2 | 83,3 | 82,0 | 84,6 |
| 3 | 3 | 92,8 | 92,0 | 93,8 |
| 4 | 3 | 88,2 | 86,8 | 89,0 |
| 5 | 7 | 84,2 | **71,7** | **92,0** |

---

## 3. Robustez: ¿el resultado depende de los pesos?

| Prueba | Resultado |
| --- | --- |
| Pesos iguales (1/3 cada uno) | Correlación de rangos con la base (Spearman) = **0,99** |
| Sin el componente C (0,5 / 0,5 / 0) | **0,94** |
| Calidad primero (0,25 / 0,5 / 0,25) | **0,98** |
| Cumplimiento primero (0,5 / 0,25 / 0,25) | **0,99** |
| **5.000 combinaciones de pesos al azar** (Dirichlet uniforme) | Los extremos son estables: Illapel queda siempre entre 1.º y 2.º, y La Higuera entre 14.º y 15.º. El centro es más incierto: Vicuña va de 4.º a 11.º |
| Correlación del IGC-0 con el tamaño (logaritmo del monto transferido) | **0,05**: el índice **no** refleja el tamaño de la comuna |
| Correlación entre componentes | A–B 0,64 · A–C 0,42 · B–C 0,62: miden cosas relacionadas, pero no redundantes |

**Conclusión:** el orden general es **robusto a los pesos**, sobre todo en los extremos. Las posiciones del medio se deben informar como **rangos**, no como un número exacto.

---

## 4. Qué se puede leer (enfoque "sin culpas")

1. **El tamaño no explica el desempeño.**
   - Las comunas del grupo 3 (Illapel, Ovalle y Andacollo) son las de mejor promedio.
   - Las dos más grandes (grupo 2) quedan bajo la media regional.
   - Esto apoya que **el problema es de gestión, no solo de recursos**, y es un argumento a favor de la herramienta.
2. **El grupo 5 es el más disperso (71,7 a 92,0).**
   - Monte Patria y Canela, pequeñas y rurales, están entre las mejores.
   - La Higuera y Salamanca, del mismo grupo, están al final.
   - **Comparar dentro del grupo** es más justo y más útil: hay pares que pueden aprender de sus vecinos. Es la idea de "comparar solo entre comunas similares" del IGC.
3. **La Higuera** combina el menor cumplimiento (63% de lo transferido en 2023 rendido) y la mayor tasa de observación. Es el caso más claro de necesidad.
4. **Coquimbo** tiene buen cumplimiento y calidad, pero la resolución más baja (48,5%). Hay $56.001 millones **en revisión**. Esto depende más de los **otorgantes** que del municipio y de que haya rendiciones recientes y grandes. Sin el componente C, Coquimbo sube. **Hay que separar lo que controla el municipio de lo que no.**
5. **Illapel encabeza el IGC-0**, a pesar de que la Contraloría observó en el IF 620/2026 el gasto de **fondos municipales propios**. Las dos cosas no se contradicen: el IGC mide **la gestión de las rendiciones de transferencias**, no la probidad ni el uso de fondos propios. **Hay que dejar ese límite escrito en la tesis.**
6. **La muestra de la tesis cubre todo el rango:** Ovalle 2.º, Paihuano 9.º, Río Hurtado 10.º, Coquimbo 13.º y La Higuera 15.º. Esto confirma la elección estratificada (sección 12.1 de [convenios-al-dia-idea-y-pitch.md](../../01-idea/convenios-al-dia-idea-y-pitch.md)).

---

## 5. Límites (declararlos en la tesis)

| Límite | Efecto | Cómo se resuelve |
| --- | --- | --- |
| La comuna incluye a **todos los ejecutores**, no solo al municipio | Mezcla municipio, servicios y privados. En La Serena, solo el 66% de lo asignado va a entidades públicas; en las demás comunas, entre el 91% y el 99% | Filtrar por ejecutor municipal con la exportación |
| **Qué significa "año"** en el filtro del mapa no está documentado | Se asumió que corresponde al año del proyecto o de la transferencia | Confirmarlo con la exportación o con la documentación del portal |
| **Cohortes pequeñas** (Andacollo: 15 proyectos en 2023) | Más incertidumbre (rango de posición de 1.º a 6.º) | Agregar años o informar intervalos |
| Son montos, no informes ni plazos | Faltan K-M1 (a tiempo), K-M3 (días para responder) y K-M5 (antigüedad) | IGC completo con datos por proyecto |
| C depende del otorgante | Puede castigar al receptor por demoras ajenas | Peso bajo; informar con y sin C |
| Es una foto (14-12-2026) | Cambia a medida que se aprueban rendiciones | Repetirlo cada trimestre: es justamente el KPI |
| Pesos definidos por el investigador | Subjetivos | Ajustarlos con las entrevistas (comparación por pares) y repetir la sensibilidad |

---

## 6. Próximos pasos

1. **Exportación de INFOSISREC** (requiere autorización): filtrar por ejecutor municipal y calcular el IGC completo, con informes a tiempo, antigüedad y monto reintegrado.
2. **Pesos con entrevistas:** agregar a la guía una pregunta de comparación por pares entre los componentes.
3. **Repetir para otras regiones**, para tener un grupo de comparación y escalar al nivel nacional.
4. **Llevarlo a la maqueta:** una vista "Tablero" con el IGC de la comuna frente a la mediana de su grupo.
