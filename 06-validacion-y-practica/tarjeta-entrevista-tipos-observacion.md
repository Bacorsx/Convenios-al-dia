# Tarjeta de entrevista: tipos de observación (T1–T14)

Fecha: 16 de diciembre de 2026. Instrumento para las entrevistas de validación. Sirve para saber la **mezcla real** de observaciones en el día a día, que puede ser distinta a la de las auditorías de Contraloría.

Responde a la recomendación de la evaluación externa: que la persona entrevistada **ordene los tipos según su frecuencia real y según su gravedad financiera**.

---

## 1. Cómo usarla

- **A quién:** personas que hayan preparado, revisado o respondido rendiciones de convenios. Por ejemplo, Finanzas, SECPLAN, Unidad de Control o encargados de programas, en ejercicio o que ya dejaron el cargo.
- **Formato:** impresa (una hoja), para que se pueda usar sin computador. Toma de 10 a 15 minutos.
- **Antes de empezar:**
  - leer el consentimiento informado y obtener la firma (ver [plan-practica-municipalidad-coquimbo.md](plan-practica-municipalidad-coquimbo.md));
  - aclarar que **no se piden nombres, casos ni documentos**, solo la experiencia general.
- **Sesgo de orden:** entregar los tipos **en tarjetas sueltas y mezcladas**, o en una lista con un orden distinto en cada entrevista.
- **Lenguaje neutral:** se habla de "tipos de observación", no de "errores" ni de "faltas" (enfoque "sin culpas").
- **En la práctica:** esta tarjeta es del proyecto de **tesis**. No se aplica en horario de práctica ni con datos del municipio de la práctica.

---

## 2. Los tipos, en lenguaje simple (lo que ve la persona entrevistada)

| Código | Tipo de observación | Ejemplo simple |
| --- | --- | --- |
| T1 | Informe mensual que no se presentó o se presentó tarde | No se informó un mes sin gasto |
| T2 | Gasto fuera de las fechas permitidas | Factura anterior a la resolución que aprueba el convenio |
| T3 | Gasto en algo que el convenio no financia, o sobre lo presupuestado | Compra cargada a un ítem que no corresponde |
| T4 | Falta el documento de respaldo, o no es válido o legible | Gasto sin factura, o escaneo sin autentificar |
| T5 | Firma faltante o de tipo incorrecto | Informe financiero sin firma electrónica avanzada |
| T6 | Montos que no cuadran | El saldo del mes no coincide con el del mes siguiente |
| T7 | Falta indicar el proyecto o la cuenta a la que se carga | Comprobante sin código de proyecto |
| T8 | Documento rendido dos veces | La misma factura en dos meses o en dos convenios |
| T9 | No se demuestra que la actividad o el servicio se hizo | Honorarios sin informe de actividades; taller sin lista de asistencia |
| T10 | El gasto no corresponde al objetivo del convenio | Gastos de funcionamiento propio cargados al proyecto |
| T11 | Un tercero (corporación, fundación, organización) no rindió bien | Una subvención sin respaldos del receptor |
| T12 | Rendición aprobada que no quedó registrada en la contabilidad | Aprobada en SISREC, pero no contabilizada |
| T13 | Problemas con facturas cedidas (*factoring*) | Pago al proveedor cuando la factura estaba cedida |
| T14 | Convenios divididos que debieron ser uno solo | Varios convenios iguales con la misma entidad |
| — | **Otro** (escribir) | — |

---

## 3. Preguntas

**P1. Frecuencia.** De su experiencia, ¿con qué frecuencia aparece cada tipo?

Escala: 0 = nunca · 1 = rara vez · 2 = a veces · 3 = seguido · 4 = casi siempre

**P2. Gravedad financiera.** Cuando aparece, ¿qué tan grave es en dinero y en consecuencias (devolver fondos, bloqueo, sumario)?

Escala: 0 = sin efecto · 1 = se corrige fácil · 2 = demora la aprobación · 3 = obliga a devolver montos chicos · 4 = devolución grande, bloqueo o sumario

**P3. Las tres principales.** Elija las **3 observaciones que más se repiten** y ordénelas (1.º, 2.º y 3.º).

**P4. Por cada una de esas tres:**

- ¿Quién la corrige? (Finanzas / SECPLAN / unidad ejecutora / tercero)
- ¿Cuánto se demora en responderla? (días)
- ¿Se podría haber detectado antes de enviar? (sí / no / a veces)

**P5. Otro.** ¿Hay algún tipo de observación frecuente que no esté en la lista?

### Hoja de respuesta

| Código | P1 Frecuencia (0–4) | P2 Gravedad (0–4) |
| --- | :---: | :---: |
| T1 | | |
| T2 | | |
| T3 | | |
| T4 | | |
| T5 | | |
| T6 | | |
| T7 | | |
| T8 | | |
| T9 | | |
| T10 | | |
| T11 | | |
| T12 | | |
| T13 | | |
| T14 | | |
| Otro: | | |

---

## 4. Cómo se analiza

**Matriz de prioridad** (promedio de las entrevistas):

```
            GRAVEDAD alta
                 │
  Vigilar        │   PRIORIDAD 1
  (raro, grave)  │   (frecuente y grave)
 ────────────────┼────────────────────  FRECUENCIA
  Baja prioridad │   Automatizar
                 │   (frecuente, poco grave:
                 │    reglas y checklist)
            GRAVEDAD baja
```

**Qué se decide con esto:**

1. **Si dominan T1–T8** (frecuentes y poco graves), se confirma que las **reglas automáticas** previenen la mayoría de las observaciones del día a día. El MVP prioriza el motor de reglas y el calendario.
2. **Si dominan T9 y T10** (como en las auditorías), el MVP prioriza el **checklist de evidencia** y la IA de apoyo.
3. Con P4 ("¿se podría detectar antes?") se estima **qué parte se puede prevenir**, que es la hipótesis de valor del producto.
4. Con P5 se ajusta la taxonomía antes de cerrarla en la tesis.

**Comparación:** se pone lado a lado la mezcla de las entrevistas (día a día) con la de las auditorías (IF 743/2023, 622/2026, 620/2026). Si son distintas, la tesis lo reporta como hallazgo.

**Cuántas entrevistas:** entre 8 y 12, repartidas entre los estratos de la muestra (sección 12.1 de [convenios-al-dia-idea-y-pitch.md](../01-idea/convenios-al-dia-idea-y-pitch.md)). Es suficiente para ordenar prioridades, no para hacer estadística.

---

## 5. Pendiente

- Integrar esta tarjeta en la **guía de entrevista completa**, junto con las preguntas sobre volumen de convenios, infraestructura, pago o financiamiento.
- Probarla primero con una persona de confianza que no participe en el estudio (piloto del instrumento).
