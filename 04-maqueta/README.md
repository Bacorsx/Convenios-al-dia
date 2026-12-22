# Maqueta del MVP: decisiones de diseño

Fecha: 16 de diciembre de 2026. Archivo: [maqueta-mvp.html](maqueta-mvp.html). Se abre con doble clic en cualquier navegador, sin instalar nada.

## Qué es

Una **maqueta funcional** (wireframe navegable) de las 6 pantallas centrales del MVP (actualizada el 16-12-2026 con la cola de trabajo y el tablero de KPI). No es el prototipo: los datos están escritos a mano y los botones no hacen nada. Sirve para:

- explicar la solución ante la comisión;
- mostrarla en entrevistas, **solo después** de las preguntas de la tarjeta T1–T14, para no sesgar las respuestas.

**Datos ficticios:** "Municipio de Valle Alto", sin logos municipales ni oficiales. Fecha simulada: lunes 12-04-2027, para que rija el plazo gradual de 2027.

## Las 6 pantallas

| Pantalla | Qué muestra | Requisitos y fuentes |
| --- | --- | --- |
| **1. Ingreso de convenio** | Ficha con los 10 contenidos del art. 26, cada uno con la página de origen y su estado (OK / Revisar / Falta / No aplica). Muestra la norma aplicable y el control de fraccionamiento. | H1; art. 26 (incluido su párrafo final sobre fraccionamiento, T14); 1° transitorio |
| **2. Calendario y riesgo** | Indicadores, próximos vencimientos (incluido un informe **sin gasto**), riesgo H15 **con motivos** y antigüedad de lo pendiente. | Art. 25; H15; RV-8 (IF 968/2024) |
| **3. Preparar rendición** | Semáforo de reglas T1–T14 y checklist de evidencia del tipo "obras". El paquete para SISREC queda bloqueado mientras haya rojos. | Arts. 11, 12 y 36; RO-4; RV-9 (IF 428/2026); T13 |
| **4. Observaciones** | Observación recibida, clasificación propuesta, borrador editable, documentos faltantes, plazo de 40 días hábiles y regla nueva propuesta desde la biblioteca. | 2° transitorio; RV-6 (IF 620/2026); módulo "Rendición sin observaciones" |
| **5. Cola de trabajo** | Tareas de la semana ordenadas por pérdida esperada × urgencia hasta completar las horas del equipo. Compara contra ordenar por fecha o por monto e indica el origen de cada dato (modelo, regla, historial). | O1; M2 (H15); R2; experimento E6 |
| **6. Tablero de KPI** | K-M1, K-M2, K-M3 y K-M5; IGC-0 de la comuna frente a la **mediana real del grupo 5 (85,1) y de la región (85,6)** del experimento E9; evolución trimestral; valor de la herramienta (K-P4, K-M6, K-P6); estado de los modelos (exactitud, calibración, deriva, alertas descartadas). | KPI de 4 niveles; [E9](../05-experimentos/e9-igc/README.md) |

## Decisiones de diseño

1. **Liviana:**
   - un solo archivo de unos 33 KB;
   - sin librerías, fuentes ni imágenes externas;
   - usa las fuentes del sistema.
   
   Cumple la meta de RI-2: menos de 1 MB por página.
2. **Se adapta a celular:** en pantallas angostas, las columnas se apilan.
3. **Modo papel (N0):** los botones "Imprimir" imprimen solo la pantalla activa, sin menús.
4. **Funciona sin JavaScript:** si está desactivado, muestra las 6 pantallas seguidas.
5. **Siempre decide una persona:**
   - "Confirmar ficha", "Aprobar regla" y "Marcar como respondida" son acciones de una persona;
   - el sistema **nunca** sube a SISREC ni firma.
6. **Riesgo explicable:** cada puntaje de riesgo muestra sus motivos.
7. **Origen visible:** cada alerta lleva una etiqueta (Regla, Modelo, IA, Cruce externo o Metadatos) y una leyenda arriba la explica. Así la persona sabe cuánto confiar y la comisión ve dónde está la IA.
8. **Lenguaje "sin culpas":** las alertas dicen qué falta y qué hacer, sin acusar a nadie.
9. **Color con texto:** cada color va acompañado de una palabra ("Falta", "Revisar", "OK"). Así se entiende en blanco y negro y por personas daltónicas.
10. **Plazos correctos según el año:**
   - **2027:** 40 días hábiles;
   - **2028:** 30 días hábiles;
   - **desde 2029:** 20 días hábiles.
   
   En 2026, los plazos del art. 25 n° 3–5 todavía no rigen. Esto se corrigió también en [convenios-al-dia-idea-y-pitch.md](../01-idea/convenios-al-dia-idea-y-pitch.md) y en [censo-sinim-y-prevencion-de-observaciones.md](../02-normativa-y-datos/censo-sinim-y-prevencion-de-observaciones.md).

## Qué falta

- Probarla en un PC de gama baja con conexión lenta simulada (sección 2.6 de [hallazgos-cgr-e-infraestructura-municipal.md](../02-normativa-y-datos/hallazgos-cgr-e-infraestructura-municipal.md)).
- La vista de captura en terreno desde el celular (fotos sin señal).
- La vista del otorgante (segunda etapa).
- Una revisión de usabilidad con 2 o 3 personas antes de las entrevistas.
- El cálculo exacto de días hábiles, con feriados. En la maqueta, el vencimiento está marcado como "estimado".

---

## Versión simple para funcionarios: [maqueta-simple.html](maqueta-simple.html)

Versión corta, pensada para mostrar a un funcionario municipal y saber si vamos bien. No tiene términos de tesis (H1, T1–T14, modelos, KPI) ni notas técnicas.

| Pantalla | Qué muestra |
| --- | --- |
| **Hoy** | Lo urgente de la semana, con semáforo y fecha |
| **Convenios** | Lista por urgencia. Al abrir uno, se ve la ficha que el sistema leyó del PDF, con lo que hay que revisar y lo que falta |
| **Rendir** | Lista de lo que falta antes de subir a SISREC y un problema detectado. El botón se activa al marcar todo |
| **Observaciones** | La observación "en simple", los días que quedan, qué juntar y un borrador editable |

**Cómo usarla en una conversación:**

1. Si se aplica la tarjeta de tipos de observación, se pasa **antes**, para no influir en las respuestas.
2. Dejar que la persona la recorra sola, sin explicar. Anotar dónde duda.
3. Preguntas sugeridas:
   - ¿Qué pantalla le serviría más en su trabajo diario?
   - ¿Qué falta o qué sobra?
   - ¿Cómo hace hoy esto mismo (Excel, cuaderno, correo)?
   - ¿Confiaría en que el sistema lea el convenio si usted lo revisa después?
   - ¿Quién más en el municipio tendría que usarla?
4. No dejar copias, no pedir datos del municipio y no presentarla como un producto a la venta: es una maqueta de tesis.
