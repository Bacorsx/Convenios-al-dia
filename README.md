# Convenios al día

Herramienta para que los municipios cumplan sus **convenios de transferencia** y rindan a tiempo, completos y sin observaciones, **antes** de subir la rendición a SISREC.

Es el proyecto de tesis (INACAP), piloteado en la Región de Coquimbo y diseñado a escala nacional.

> Esta carpeta contiene **solo** "Convenios al día". La idea anterior, **Ficha del Vecino** (reportes de vecinos con foto e inspección en terreno), está en `D:\Proyectos\FichaDelVecino`, junto con las ideas intermedias (Cartera Royalty, asistente financiero), en su carpeta `investigacion/`.

## Para empezar

1. **La idea y el pitch:** [01-idea/convenios-al-dia-idea-y-pitch.md](01-idea/convenios-al-dia-idea-y-pitch.md)
2. **Ver la app:** abrir con doble clic [04-maqueta/maqueta-simple.html](04-maqueta/maqueta-simple.html), la versión para funcionarios. La versión completa para la comisión es [04-maqueta/maqueta-mvp.html](04-maqueta/maqueta-mvp.html).
3. **Por qué es una tesis de ingeniería:** [01-idea/nivel-ingenieria-tesis.md](01-idea/nivel-ingenieria-tesis.md)

## Contenido

| Carpeta | Qué hay |
| --- | --- |
| [00-origen/](00-origen) | Cómo se llegó a la idea: el problema que se paga (fondos perdidos o bloqueados) y la crítica que descartó la versión anterior |
| [01-idea/](01-idea) | Idea, pitch, alcance, muestra de 5 comunas, nivel de ingeniería y evaluación externa |
| [02-normativa-y-datos/](02-normativa-y-datos) | Res. CGR 2/2026; INFOSISREC; Censo y SINIM; segmentación de las 15 comunas; informes de Contraloría; datos en Chile; infraestructura municipal |
| [03-diseno/](03-diseno) | Especificación de IA, ML y KPI (modelos M1–M9, experimentos E1–E9, MLOps); requisitos de adaptabilidad (niveles N0–N3) |
| [04-maqueta/](04-maqueta) | Maqueta simple (4 pantallas) y maqueta completa (6 pantallas), con sus notas |
| [05-experimentos/](05-experimentos) | E9: línea base del índice de gestión de convenios (IGC-0) de las 15 comunas, con su script |
| [06-validacion-y-practica/](06-validacion-y-practica) | Tarjeta de entrevista T1–T14; mercado y acceso a datos; plan de práctica separado de la tesis |

## Estado (22-12-2026)

| Listo | Pendiente |
| --- | --- |
| Idea, pitch y muestra justificada | Entrevistas de validación (tarjeta lista; falta la guía completa) |
| Normativa, datos públicos e informes de Contraloría | Exportación de INFOSISREC (no autorizada aún): E2, E3 y el IGC completo |
| Especificación de IA, ML y KPI | E1 (lectura de convenios), E4 (reglas y anomalías), E8 (infraestructura débil) |
| Maquetas simple y completa | Evaluación económica y matriz de trazabilidad |
| E9: IGC-0 calculado | Revisar la rúbrica de ingeniería de INACAP |

## Reglas del proyecto

- La tesis usa **solo datos públicos y entrevistas con consentimiento**, separada de la práctica en la Municipalidad de Coquimbo.
- Enfoque **"sin culpas"**: no se nombra a funcionarios ni a privados.
- Las demos usan datos ficticios y **sin logos** municipales ni oficiales.
- Todos los datos y la IA, **en Chile**.

## Enlaces a la carpeta anterior

Algunos documentos citan antecedentes que quedaron en `FichaDelVecino/investigacion/`:

- `benchmark-internacional-cartera-royalty.md`
- `producto-v3*.md`
- `critica-destructiva.md`
- `escaneo-decisiones-region-coquimbo.md`
- `mercado-terreno-sin-conexion.md`

Esos enlaces funcionan mientras las dos carpetas sigan juntas en `D:\Proyectos`.
