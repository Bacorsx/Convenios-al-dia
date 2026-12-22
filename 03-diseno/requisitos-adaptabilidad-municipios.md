# Requisitos de adaptabilidad: "Convenios al día" para todo tipo de municipio

Fecha: 15 de diciembre de 2026. **Decisión del usuario:** la tesis y el producto deben funcionar:
1. **con o sin las herramientas nuevas** que el Estado entregue a los municipios;
2. en **municipios grandes y pequeños**;
3. en municipios **digitalizados y no digitalizados**.

Relacionado: [normativa-res-2-2026-y-otros.md](../02-normativa-y-datos/normativa-res-2-2026-y-otros.md), [plan-practica-municipalidad-coquimbo.md](../06-validacion-y-practica/plan-practica-municipalidad-coquimbo.md).

## 1. Herramientas nuevas que pueden llegar (y que no se pueden dar por hechas)

| Herramienta | Estado conocido | Riesgo si el producto depende de ella |
| --- | --- | --- |
| **Ley 21.180 de Transformación Digital** (expediente electrónico, notificaciones electrónicas, interoperabilidad) | Implementación gradual por grupos de municipios; el **plazo final es el 31-12-2027**. Las fuentes muestran **expediente electrónico en 2026** y notificaciones en 2027, pero no se pudo confirmar qué grupo va en cada fase. ([guía de implementación](https://wikiguias.digital.gob.cl/Manuales/implementacion-ltde); [ACHM](https://www.achm.cl/wp-content/uploads/2025/12/Ley-N°21.180.pdf); [BCN](https://www.bcn.cl/leychile/navegar?idNorma=1177223)) | Muchos municipios llegarán tarde o a medias |
| **Sistema de Gestión Municipal (SGM) web de SUBDERE** | Plan por etapas con marcha blanca ([ACHM](https://www.achm.cl/wp-content/uploads/2025/12/Sistema-de-Gestion-Municipal-Web-Subdere.pdf)); no se sabe qué municipios lo usan ni qué módulos tiene | Adopción incierta; cambios de proveedor |
| **SISREC** (Contraloría) | Obligatorio; no se encontraron anuncios de alertas nuevas | Si agrega calendario y alertas, **una parte del producto queda repetida** |
| **Conexión SUBDERE–Contraloría** por web service (datos financieros mensuales de los 345 municipios) | Existe ([presentación SINIM](https://www.sinim.gov.cl/desarrollo_local/presentacionesJAT/archivos/PPT_Jornada_Fimu_20250813.pdf)) | Acceso no abierto a terceros |
| **ERP municipales** (CAS Chile, SMC, Insico y otros) | Cada uno distinto; exportaciones a planilla, rara vez una API | Depender de un proveedor deja fuera al resto |

**Hallazgo adicional:** las bases del **Fondo de Modernización Municipal (SIFIM) 2026** usan el comportamiento en SISREC como criterio de evaluación y **exigen tener SISREC al día y sin reintegros pendientes** ([SUBDERE, capacitación SIFIM 2026](https://www.subdere.gov.cl/sites/default/files/noticias/archivos/Capacitaci%C3%B3n%20Fondo%20Modernizaci%C3%B3n%20Municipal%20SIFIM%202026_1.pdf)). Es **otro costo directo** de estar atrasado, además del bloqueo del art. 38 de la Res. 2/2026.

## 2. Principio de diseño: un núcleo que no depende de nada, con conectores opcionales

```
            ┌─────────────────────────────────────────────┐
            │ NÚCLEO (funciona siempre)                    │
            │ - Ficha del convenio (campos del art. 26)    │
            │ - Motor de plazos (Res. 30 / Res. 2, por año)│
            │ - Calendario y alertas                       │
            │ - Lista de documentos por rendición          │
            │ - Riesgo de observación (H15, modelo base)   │
            └──────────────▲──────────────────────────────┘
                           │ entradas (cualquiera sirve)
   ┌──────────────┬────────┴───────┬────────────────┬──────────────────┐
   │ Manual       │ PDF o foto del │ Planilla Excel │ Conectores       │
   │ (formulario) │ convenio (IA)  │ (importar)     │ (ERP, SGM, 21.180,│
   │              │                │                │  INFOSISREC)     │
   └──────────────┴────────────────┴────────────────┴──────────────────┘
```

- **Regla 1:** **ninguna función esencial depende de un conector.** Los conectores solo **ahorran digitación**.
- **Regla 2:** si llega una herramienta oficial que hace lo mismo, el producto **la usa como fuente** en vez de competir con ella. Ejemplo: si SISREC agrega alertas, el producto importa sus estados y sigue aportando lo que SISREC no hace:
  - leer el convenio;
  - revisar la rendición antes de subirla;
  - ver juntos todos los otorgantes;
  - ofrecer la vista para la autoridad.
- **Regla 3:** **toda salida se puede imprimir o exportar** (PDF, Excel, correo). Nadie queda obligado a entrar a una plataforma.
- **Regla 4:** **nada se escribe en sistemas oficiales.** El producto prepara; la persona sube a SISREC.

## 3. Niveles de madurez digital y cómo funciona en cada uno

| Nivel | Situación típica | Cómo entra la información | Cómo sale | Requisito técnico |
| --- | --- | --- | --- | --- |
| **N0: papel** | Convenios impresos, control en cuaderno; 1–2 personas hacen todo; conectividad irregular | Foto o escaneo del convenio (OCR + IA), o formulario simple | **Calendario impreso**, recordatorios por correo o WhatsApp oficial, lista de documentos imprimible | Navegador básico o teléfono; **funciona con mala conexión** (guarda localmente y sincroniza después) |
| **N1: planillas** | Excel por convenio o por unidad, correo | Importar la planilla existente (plantilla tolerante) + PDF | Excel actualizado + alertas por correo | Navegador |
| **N2: ERP con exportación** | ERP contable, SISREC al día, varias unidades | Exportaciones del ERP + INFOSISREC + PDF | Panel por unidad y por otorgante; vista de autoridad | Navegador; usuarios por unidad |
| **N3: integrado** | ERP con API, expediente electrónico (Ley 21.180), SGM | Conectores automáticos | Además: integración con la gestión documental municipal | Conectores; políticas de seguridad formales (Ley 21.663) |

**Un mismo municipio puede estar en niveles distintos por unidad.** Por ejemplo, Finanzas en N2 y Salud en N1. El nivel se configura **por unidad**, no por municipio.

## 4. Municipios grandes y pequeños

| Aspecto | Municipio pequeño (ej.: comunas rurales de la región) | Municipio grande (ej.: Coquimbo, La Serena) |
| --- | --- | --- |
| Volumen | Decenas de convenios | Cientos (Coquimbo: **417** como ejecutora en SISREC) |
| Personas | Una persona hace convenios, rendición y más | Varias unidades: Finanzas, SECPLAN, Salud, Educación |
| Dolor principal | **Olvidar un plazo** y perder fondos o quedar bloqueado; sin respaldo si la persona se va | **Coordinar** a muchas unidades; ver el riesgo total |
| Qué necesita | Simplicidad, calendario, lista de documentos, plantillas | Roles, paneles por unidad, priorización por riesgo, vista para la autoridad |
| Modo de uso | **Modo simple:** una sola persona, sin roles | **Modo completo:** roles por unidad, flujos de aprobación |
| Precio y compra | Muy bajo o gratuito (Compra Ágil, o pagado por el GORE o una asociación de municipios) | Licencia anual; Compra Ágil o licitación |
| Soporte | Capacitación corta, manual impreso, soporte remoto | Integración con el ERP, capacitación por unidad |

**Canal para los pequeños:** el **GORE** o una **asociación de municipios** puede contratar el servicio para varias comunas a la vez. Así un municipio chico no tiene que comprar solo.

## 5. Cómo afecta a la IA y al ML de la tesis

| Componente | Requisito de adaptabilidad |
| --- | --- |
| **H1: lectura de convenios** | Debe funcionar con **PDF digital, escaneos y fotos de teléfono**. Evaluar el resultado **por tipo de documento**. Si la confianza es baja, la ficha va a revisión humana. |
| **H15: riesgo de observación o atraso** | **Modelo base** solo con variables disponibles para **todos** los municipios: INFOSISREC (otorgante, monto, tipo, plazos, historial) y SINIM y tipología SUBDERE. Las **variables extra** (ERP, tiempos internos) son opcionales y mejoran el modelo, pero no son obligatorias. Evaluar el desempeño **por tamaño y tipología** de municipio, para que no funcione solo en los grandes. |
| **Motor de plazos** | Determinista, sin IA; reglas configurables por año y por norma (Res. 30 / Res. 2 con su gradualidad). |
| **Costo de cómputo** | Modo de bajo costo para municipios pequeños: OCR local, LLM solo para la extracción, sin procesamiento continuo. |

## 6. Cómo se demuestra en la tesis (sin datos internos)

1. **Muestra de municipios distintos de la Región de Coquimbo** con datos públicos de INFOSISREC: grandes (Coquimbo, La Serena), medianos (Ovalle, Illapel) y pequeños (por ejemplo Río Hurtado, La Higuera, Canela, Punitaqui). Confirmar la tipología SUBDERE de cada uno.
2. **Pruebas de H1** con convenios publicados, de distinta calidad: PDF nativo, escaneado, foto.
3. **Escenarios de evaluación** del prototipo:
   - N0: una persona, convenio en papel, entrada por foto, salida impresa;
   - N1: importar una planilla;
   - N2: importar una exportación de INFOSISREC.
   
   Cada escenario se evalúa con voluntarios con consentimiento: funcionarios fuera de horario, exfuncionarios o expertos.
4. **Prueba "sin herramientas nuevas":** el prototipo funciona completo usando solo entrada manual, PDF y planilla, **sin ningún conector**.
5. **Prueba "con herramientas nuevas":** demostrar un conector de ejemplo con datos públicos (importar INFOSISREC) como prueba de que el diseño admite fuentes externas.

## 7. Nuevos requisitos (para el documento de requisitos de la tesis)

| ID | Requisito |
| --- | --- |
| RA-1 | Todas las funciones esenciales operan sin conectores externos. |
| RA-2 | La información se puede ingresar por formulario, PDF o foto, o planilla. |
| RA-3 | Todas las salidas se pueden imprimir y exportar a PDF y Excel. |
| RA-4 | Funciona con conexión intermitente (guarda localmente y sincroniza). |
| RA-5 | Modo simple (un usuario, sin roles) y modo completo (roles por unidad). |
| RA-6 | El nivel de madurez digital se configura por unidad. |
| RA-7 | Los conectores son módulos independientes; si una fuente oficial cambia o desaparece, el núcleo sigue funcionando. |
| RA-8 | Si aparece una herramienta oficial equivalente, el sistema la importa como fuente en lugar de duplicarla. |
| RA-9 | El modelo H15 tiene una versión base con variables públicas, disponible para todos los municipios. |
| RA-10 | Las métricas de IA y ML se reportan por tamaño de municipio y por tipo de documento. |
| RA-11 | El sistema no escribe en sistemas oficiales (SISREC, ERP); solo prepara. |
| RA-12 | Bajo costo de operación para municipios pequeños; posibilidad de contratación agrupada (GORE o asociación). |

## 8. Pendientes

1. ~~Tabla de grupos y fases de la Ley 21.180~~ y ~~tipología SUBDERE de las 15 comunas~~: **resuelto** en [segmentacion-comunas-region-coquimbo.md](../02-normativa-y-datos/segmentacion-comunas-region-coquimbo.md). Coquimbo y La Serena son del grupo B; las otras 13 comunas, del grupo C.
3. **Qué municipios de la región usan SGM** (Mercado Público o transparencia).
4. **Descarga de INFOSISREC** para la muestra de municipios: pendiente de autorización del usuario.
