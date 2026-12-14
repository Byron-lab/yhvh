# 02 · Sesión, escenas, luces y vivo en el Force

Síntesis del manual oficial (v1.0 a v3.9), las notas de versión 3.0.5/3.5 y la experiencia de la comunidad. Las fuentes están al final. Los nombres de menú cambian entre versiones: confírmalos en el manual de tu firmware.

## 1. La lógica de la matriz 8×8

- **Columnas = pistas**, **filas = escenas** ("rows"). Cada pad es un slot de clip. Matrix Mode muestra la misma cuadrícula 8×8 en la pantalla.
- **Lanzar una fila** dispara todos sus clips a la vez. Una pista marcada **"Exclude from row launch"** no se toca al lanzar filas. Así una voz *a capella* o un drone sigue sonando mientras cambias las escenas de abajo.
- **Launch Mode por clip:** *Trigger* (cada toque reinicia el clip) o *Toggle* (un toque inicia, otro detiene). Se configura con **Edit + pad** → nombre, color, launch quantize, launch mode y program change.
- **Launch Quantize** es global, pero cada clip puede tener el suyo. Ejemplo: el loop rítmico entra a 1 compás y un *one-shot* de voz entra a 1/4.
- **Shift + Launch** abre la configuración del modo Launch. Si mantienes Launch, eliges la división del *note repeat*.
- Si **mantienes un botón de modo**, cambias de modo solo mientras lo tienes pulsado. Sirve para ir a Mixer o a Knobs y volver sin perder la vista de clips.
- Desmarca **"Tapping a clip selects it"** para que tocar un pad solo lance el clip. Es más seguro en vivo.

## 2. Filas como forma de la canción (3.5+)

- **Follow Actions por fila:** mantén pulsada la fila en Matrix Mode → *Edit Row* → *Settings* → *Follow Action*. Así una canción entera avanza sola (Intro → A → B → …). **Limitación:** se aplican a la fila entera, no a un clip suelto.
- **Tempo por fila / automatización de tempo (3.5):** una fila puede lanzarse **con cambio de tempo**. También puedes escribir eventos de tempo en List Edit (pestaña *Tempo*) o en *Sequence Tempo* (Grid View → Global). Hay que tener el **sync apagado** para que funcione.
- **Arranger (3.0.5+):** graba en una línea de tiempo lo que lanzas en la matriz. Antes de grabar, configura **REC para que apunte al arreglo** y no a la matriz.
- **Ojo:** los **movimientos del crossfader no se graban** en el arreglo. El truco de la comunidad es hacer una **macro que mueva el volumen de las pistas A/B** y automatizar esa macro.

## 3. Luces: qué significa cada pad

| Estado | Luz |
|---|---|
| Clip sonando | **parpadeo lento verde**, y la pantalla muestra el cabezal |
| Clip vacío | apagado o tenue |
| Color del clip | lo eliges en *Color* (Edit + pad). Puede heredar el color de la pista |
| Colores propios de pads | desmarca **"Pads follow track color"** → **Edit Pad Colors** |
| Step sequencer | el color indica la velocidad (rojo = fuerte, amarillo = suave) |
| XYFX | **azul = efectos sincronizados al tempo**, **verde = efectos manuales** |

**Convención recomendada** (propuesta propia, coherente con cómo Akai agrupa sus racks por familia): **un color por familia** (percusión, bajo, armonía, voces, FX/transiciones) y **la intensidad sube hacia abajo en las filas**.

## 4. Perillas y macros (3.0.5+)

- **Edit + perilla 1–8** abre la pantalla *Knobs Macro*. Cada macro puede mover **varios parámetros** con rango propio y modo **Momentary** (vuelve al soltar), **Toggle** o **Trigger** (envía siempre el máximo del rango). Es el mismo lenguaje que decodificamos en los racks de fábrica ([doc 01](01-lo-que-revelan-los-archivos-de-fabrica.md)).
- **Pad Grid macros:** *Macros → Pad Grid*, en bancos de 16 pads. **Mantén KNOBS y pulsa LAUNCH** para partir los pads: la mitad lanza clips y la otra mitad dispara macros. Ejemplo del foro: A01 silencia un grupo de pistas y A02 enciende a la vez delay, reverb y filtro.
- Fuentes de modulación para macros: **perillas, crossfader, pads y la pantalla táctil (XY)**.
- **XYFX:** el dedo en la pantalla controla el efecto. **Latch** (abajo a la izquierda) deja el marcador fijo al soltar.
- Las **perillas Q-Link con pantalla OLED** muestran el nombre de la macro. Por eso conviene la convención `[M]`, `[T]` y `[Tr]`. **Shift + perilla** = ajuste fino.

## 5. Crossfader y mezcla

- Mantén **Assign A/B** y pulsa el botón de asignación de pista para mandar la pista al lado A o B. **Shift + Assign A/B** borra las asignaciones.
- Uso típico: lado **A** = versión "seca/de canción", lado **B** = versión "dub/FX" (los mismos stems con otro rack). El crossfader hace la transición.
- Cue/Master permite **preescuchar** un clip por auriculares antes de lanzarlo.

## 6. Cómo trabajan los creadores de proyectos para Force (patrones del mercado)

- **Another Machines – Techno Project #01/#02:** proyectos de **31 y 17 escenas** (uno pide firmware 3.2), que se entregan como `.xpj` + su carpeta de datos del proyecto para copiar a SD/SSD.
- **Wolfgang Grows:** vende el proyecto de su *live set* real. Pide actualizar el firmware y copiar el `.xpj` con su carpeta por USB, SD o cable.
- **Maxipok:** proyecto completo de un tema, gratis para *patrons*.
- Patrón común: **una canción = un bloque de filas**, y el set entero vive en un solo proyecto con muchas escenas. Lo que se vende es la **estructura** (filas, macros, racks), no solo los sonidos.

## 7. Advertencias reales de usuarios

- Un usuario lo encontró poco fiable como centro único de un rig en vivo. **Ensaya con el proyecto final y lleva un respaldo** (stems en otro dispositivo).
- La exportación a DAW y el *mixdown* tienen limitaciones. Desde 3.5 hay más opciones de exportación y **MPC Stems** (licencia aparte).

---

### Fuentes
- [Force User Guide v3.5 (Akai/inMusic)](https://cdn.inmusicbrands.com/Software/Force%20-%20User%20Guide%20-%20v3.5.pdf) · [v3.3](https://cdn.inmusicbrands.com/akai/Force/330_dsghdfgt/Force%20-%20User%20Guide%20-%20v3.3.pdf) · [v3.9](https://cdn.inmusicbrands.com/Software/15JM26PSBC/Force%20-%20User%20Guide%20-%20v3.9.pdf) · [v1.0 en ManualsLib](https://www.manualslib.com/manual/1573562/Akai-Force.html)
- [Notas de versión Force 3.5](https://cdn.inmusicbrands.com/Software/Force%203.5%20Firmware%20Update%20Release%20Notes.pdf) · [MusicRadar: 3.5](https://www.musicradar.com/music-tech/we-listened-to-the-community-and-this-release-is-our-answer-akai-drops-major-firmware-update-for-force-groovebox-with-stem-separation-and-plugin-support) · [Synthtopia: 3.0.5](https://synthtopia.com/?p=119406) · [Practical Audio Lab: crítica 3.5 beta](https://practicalaudiolab.substack.com/p/akai-force-35-beta-update-first-impressions)
- [Sound On Sound: reseña](https://www.soundonsound.com/reviews/akai-force) · [Mixdown](https://mixdownmag.com.au/?p=73825) · [Sweetwater quickstart](https://www.sweetwater.com/sweetcare/articles/akai-force-quickstart-guide/) · [The DJ Shop: tutoriales](https://www.thedjshop.co.uk/blog/Akai-Force-Tutorials)
- Foros: [MPC-Forums (crossfader/arranger)](https://www.mpc-forums.com/viewtopic.php?p=1864990) · [MPC-Forums (follow actions)](https://www.mpc-forums.com/viewtopic.php?p=1896151) · [MPC-Forums (Performance FX Template)](https://www.mpc-forums.com/viewtopic.php?p=1851383) · [sequencer.de (macros)](https://www.sequencer.de/synthesizer/goto/post?id=2021422) · [Elektronauts](https://www.elektronauts.com/t/akai-force/70106?page=135)
- Proyectos: [Another Machines #01](https://anothermachines.gumroad.com/l/eaffx) · [#02](https://anothermachines.gumroad.com/l/qzytg) · [Wolfgang Grows set 2024](https://wolfganggrows.gumroad.com/l/ksyip) · [Set no. 2](https://wolfganggrows.gumroad.com/l/jfrrz) · [Maxipok](https://www.patreon.com/maxipokmusic/shop/akai-force-project-file-music-for-free-115406)
- Contenido de fábrica analizado: [TheKikGen/MPC-LiveXplore](https://github.com/TheKikGen/MPC-LiveXplore)
