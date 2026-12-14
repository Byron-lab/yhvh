# Akai Force · Investigación de sesiones, estructuras, efectos y macros

| Documento | Contenido |
|---|---|
| [01 · Lo que revelan los archivos de fábrica](01-lo-que-revelan-los-archivos-de-fabrica.md) | 95 racks de FX, 54 progresiones y 80 arpegios de Akai **decodificados**: orden de efectos, lenguaje de macros (`[M]` `[T]` `[Tr]`, rangos limitados o invertidos, perilla bipolar, snapshots), largos de clip |
| [02 · Sesión, escenas, luces y vivo](02-sesion-escenas-luces-y-vivo.md) | **Verificado con el manual v3.7** (con páginas): matriz, filas (Follow Actions, Snapshot, Insert & Capture, tempo), Legato, Pad Color Mode, Q-Link Edit (Project 1–2, 16 escenas de crossfader, XY Pad, Pad Grid, Envelope Follower), XYFX, Arranger, Retrospective Record, Looper, plantillas y demos |
| [03 · Plantilla Mattú Arú](03-plantilla-mattu-aru.md) | Propuesta de plantilla: 8 pistas con colores, 8 filas por tema, 8 macros, botonera de 16 pads, racks y flujo estudio → vivo |
| [04 · Demos, compras y técnicas de DJ](04-demos-compras-y-tecnicas-dj.md) | Cómo recuperar los demos de Akai, proyectos de pago recomendados, MPC Stems, herramientas de DJ del Force (TouchFX, XYFX, Kill EQ, Half Speed…) y 8 recetas de transición |
| [`datos/`](datos/) | Salida cruda del análisis (cadenas + macros de cada rack; progresiones y arpegios) |
| [`/tools/akai-force/`](../../tools/akai-force/) | Scripts para leer `.xfx`, `.progression` y arpegios `.mid` de tu propio Force |

## Hallazgos clave en 5 líneas
- Akai arma racks de **4 slots** con un orden fijo: **limpiar → controlar → color → espacio**. En los retornos el **compresor va al final**.
- Sus macros **casi nunca abren un parámetro completo**. Usan rangos de 0→0.5, rangos invertidos y **perillas partidas en dos zonas** (filtro DJ LPF/HPF).
- Una sola perilla puede **encender efectos apagados** y mover 3–4 parámetros (`Infinity`, `Wash Out`), o **saltar a 15 valores** como snapshot (`Lo-Fi Madness`).
- Los clips y arpegios viven en **1 o 4 compases**, y las progresiones en bloques de **8/16** acordes.
- En vivo: **voz fuera del lanzamiento de filas**, **una fila por sección**, **follow actions y tempo por fila** (3.5+), y **el crossfader no se graba**: hay que usar una macro.
- **El Force trae proyectos demo de Akai** (*New Project Dialog → Demo*): son los proyectos de los ingenieros que se pueden abrir y estudiar directamente en el equipo.
- Herramientas poco usadas que cambian el show: **Snapshot por fila**, **Legato**, **16 escenas de crossfader**, **Envelope Follower** (la voz controla otras pistas) y **Looper** con export a pista.
