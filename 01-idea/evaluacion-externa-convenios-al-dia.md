# Evaluación de una revisión externa de "Convenios al día"

Fecha: 15 de diciembre de 2026. El usuario pegó una evaluación externa de la propuesta (ver [infosisrec-region-coquimbo.md](../02-normativa-y-datos/infosisrec-region-coquimbo.md) y [perdida-fondos-transferencias-problema-pagable.md](../00-origen/perdida-fondos-transferencias-problema-pagable.md)). Aquí se separa lo que se adopta, lo que se corrige y lo que choca con las reglas del proyecto.

## 1. Lo que se adopta

| Recomendación | Por qué se acepta |
| --- | --- |
| Posicionarse como **"copiloto previo a SISREC"** | Coincide con la conclusión del benchmark: el Estado construye el lado del control, no la gestión interna del municipio |
| **Licencia regional vía GORE** para comunas con equipos pequeños | Ya estaba en el modelo de ingresos; se refuerza con los datos de INFOSISREC (Río Hurtado, Paihuano, La Higuera con alto % observado) |
| H1 con **OCR local + LLM con salida JSON estricta + validación humana** | Los convenios suelen venir escaneados o timbrados; reduce el costo y la dependencia de una API externa |
| **Mapear los ERP municipales** y la "competencia" de Excel, Trello y Notion en el estado del arte | Evita el "eso ya existe" en la defensa. El diferenciador es leer el convenio, extraer obligaciones cualitativas, avisar y predecir |
| **Exportar e importar CSV o Excel** compatibles con los ERP, sin reemplazarlos | Coherente con la decisión de no conectarse en vivo |
| Métricas claras: **precision, recall, F1** y **reducción del tiempo de revisión** | Agrega una métrica de valor (tiempo) además de las del modelo |
| Pregunta de entrevista: **"¿Qué documento es el que más se les olvida pedir?"** | Buena pregunta de descubrimiento del dolor; se suma a la guía |

## 2. Lo que se corrige

| Afirmación de la evaluación | Corrección |
| --- | --- |
| "Verificar la Res. 30 y sus actualizaciones" | **Ya verificado:** la **Res. N° 2/2026** rige desde el 01-07-2026 y deroga la Res. 30/2015; conviven según la fecha de cada transferencia. **Falta** confirmar si mantiene el bloqueo de fondos con rendiciones pendientes |
| "Portal de datos abiertos de la Contraloría (INFOSISREC)" | INFOSISREC es un **portal de consulta** con búsqueda protegida por reCAPTCHA y botón "Exportar". **No se confirmó** que sea un portal de datos abiertos ni cuál es la licencia de los datos (el sitio declara Apache 2.0, que es una licencia de software) |
| "114.000 registros dan una base robusta para H15" | Es cierto en volumen, pero **la etiqueta debe construirse con cuidado:** "observado" es un monto, no un estado binario del proyecto, y muchos proyectos siguen en ejecución (sin resultado final). Hay que definir la variable objetivo (p. ej., ">X % del monto rendido observado" o "saldo por rendir después de la fecha máxima") y usar **solo proyectos cerrados o vencidos** para entrenar |
| "Acotar H6 a variables de ChileCompra" | Las variables sí, pero **la etiqueta de H6 (término anticipado o paralización) no está en ChileCompra:** OCDS tiene 0 hitos y pocas modificaciones. Sin GEO-CGR no hay etiqueta. **Consecuencia:** H6 depende de un dato de uso solo académico, mientras que H15 usa datos de la Contraloría con licencia por confirmar. **Se propone que H15 pase a ser la hipótesis principal de ML y H6 quede secundaria** |
| "Los convenios firmados en noviembre o diciembre tienen altísima tasa de atraso" | **Hipótesis no verificada.** Es una buena variable candidata (presión de cierre presupuestario), pero debe probarse con los datos, no afirmarse |
| ERP "SMC, CAS-Chile, Gestión Municipal" | Nombres plausibles pero **no verificados** en esta investigación. Además, el **SGM de SUBDERE** es el ERP gratuito que escalará en 2027; debe estar en el mapa |

## 3. Lo que choca con las reglas del proyecto (decisión del usuario)

| Recomendación | Regla vigente | Opciones |
| --- | --- | --- |
| Entrevistar a **funcionarios de municipios de la región** (Coquimbo, La Serena, Andacollo, Vicuña, Monte Patria) | **No contactar al GORE ni a los municipios hasta tener prototipo** | (a) Mantener la regla y entrevistar a **exfuncionarios**, contadores y docentes con experiencia municipal. (b) Hacer **entrevistas académicas** (con carta de INACAP, sin mostrar producto ni vender). (c) Levantar la regla |
| Conseguir que **2–3 municipios entreguen sus convenios en PDF** para el piloto | Misma regla | Para la tesis: usar **convenios públicos** (transparencia activa, decretos publicados, documentos de los GORE). El piloto con municipios queda para después del prototipo |

## 4. Ajustes propuestos para la v4

1. **H15 (rendición observada o atrasada) pasa a ser la hipótesis principal de ML**, sujeta a confirmar la licencia de los datos de INFOSISREC.
2. **H1** se mantiene como núcleo, con un pipeline OCR local + LLM con esquema + validación humana.
3. **H6 queda secundaria o como trabajo futuro**, porque depende de GEO-CGR (solo académico) para la etiqueta.
4. El estado del arte incluye **ERP municipales, el SGM de SUBDERE, SISREC/INFOSISREC y las herramientas genéricas** (Excel, Trello, Notion).
5. Las métricas incluyen **F1 y recall** de los modelos y **minutos ahorrados por convenio revisado**.

## 5. Pendientes que siguen abiertos

1. La **Res. N° 2/2026:** ¿mantiene el bloqueo de fondos?
2. La **licencia de los datos** de INFOSISREC y si hay una vía oficial de descarga masiva.
3. **Decisión sobre las entrevistas** (§3).
