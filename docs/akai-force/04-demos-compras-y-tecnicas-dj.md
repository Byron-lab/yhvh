# 04 · Demos de Akai, proyectos que valen la pena y técnicas de DJ en el Force

## 1. ¿Se pueden descargar los demos de Akai?

**No hay una página pública con los proyectos demo del Force.** Son parte del *Factory Content* con derechos de Akai y se consiguen así:

1. **Ya están en tu Force.** Ve a *Preferences → Project Defaults → New Project Dialog = Demo* (o *Demo/Template/Recent*), luego *Menu → New Project* y elige un demo. Guárdalo con otro nombre en la SD (Save) para estudiarlo o pasármelo.
2. **Si los borraste:** entra a tu cuenta en **akaipro.com → My Products (Product registrations)**, registra el Force con su número de serie y, en *Software downloads*, busca **"Factory Content"**. Este es el procedimiento que describen los usuarios del foro para la línea MPC; para el Force no está confirmado.
3. **Si no aparece:** escribe a **soporte de Akai** con tu número de serie. En los foros es la vía que funciona.
4. En el foro hay un caso de *"Demo/Template/Recent (not installed)"*: si el diálogo dice que no están instalados, aplica el punto 2 o 3.

Fuentes: [MPC-Forums: reinstalar contenido de fábrica](https://www.mpc-forums.com/viewtopic.php?f=48&t=188176) · [Demo/Template/Recent not installed](https://www.mpc-forums.com/viewtopic.php?p=1894083) · [Restaurar contenido](https://www.mpc-forums.com/viewtopic.php?p=1894193)

## 2. Proyectos de pago o gratis que vale la pena estudiar

**Aviso honesto:** no encontré **ninguna plantilla "de DJ" específica para el Force**. Lo que se vende son **live sets completos**: proyectos con filas, macros y racks hechos por artistas. Sirven para ver cómo resuelven transiciones y efectos; para el uso tipo DJ hay que construir la capa de efectos (sección 3). No pude abrir las páginas de venta desde esta sesión, así que **confirma el precio y la fecha de actualización** antes de comprar.

| Proyecto | Qué trae (según la ficha) | Precio aprox. | Por qué estudiarlo |
|---|---|---|---|
| **[Wolfgang Grows – Techno live set 2024](https://wolfganggrows.gumroad.com/l/ksyip)** | **32 escenas, 26 pistas**, solo plugins de fábrica, **presets y cadenas de FX** | desde €15 | **La primera compra que recomiendo**: es grande, reciente y trae FX chains. Ves cómo un artista organiza 26 pistas en vivo |
| [Wolfgang Grows – Set no. 2 (Deep Melodic Techno)](https://wolfganggrows.gumroad.com/l/jfrrz) | Deep/melodic techno y tech house, plugins de fábrica | desde €3 | Barato. Encaja con lo melódico y orgánico de Arutrónica |
| [Alex Fain – colección Akai Force (Payhip)](https://payhip.com/AlexFainMusicContents/collection/akai-force) · [Techno 76 min](https://payhip.com/b/a1jER) | Sets de **deep melodic de 60 min** y **dub techno**. El de techno trae **20 filas × 8 pistas**, loops libres de regalías | ~€15 | Estructura de 8 pistas como la nuestra. Sus videos en YouTube muestran el set tocado en vivo |
| [Another Machines – Techno Project #01](https://anothermachines.gumroad.com/l/eaffx) · [#02](https://anothermachines.gumroad.com/l/qzytg) | 31 y 17 escenas (uno pide firmware 3.2) | ver ficha | Proyecto por canción, bueno para ver la forma por filas |
| [Maxipok – "Music For A Machine"](https://www.patreon.com/maxipokmusic/shop/akai-force-project-file-music-for-free-115406) | Proyecto de un tema | gratis para *patrons* | Un tema completo y cerrado |

Tip de los vendedores: **al descomprimir se puede renombrar la carpeta de samples** y el Force no los encuentra. Revisa que la carpeta se llame igual que el `.xpj`.

### Complementos oficiales que sí valen la pena
- **[MPC Stems](https://www.musicradar.com/news/akai-mpc-standalone-stem-separation)** (akaipro.com/stems; se activa en *Preferences → Activate Plugins*, manual v3.7 p. 251). Separa cualquier sample en **voz, bajo, batería y otros**, y los pone en 4 capas de un pad. **No es en tiempo real:** procesas antes y tocas después. Sirve para **remixar en vivo canciones ajenas o versiones nuestras**. La prensa reporta calidad irregular en el modo standalone.
- **Expansiones Native Instruments:** según el [FAQ de Akai](https://support.akaipro.com/en/support/solutions/articles/69000864876-mpc-edition-native-instruments-expansion-packs-setup-guide-faq), el Force es compatible **desde el firmware 3.6**.

### Material gratis (tutoriales)
- [MPC-Forums: Force Macros Tips, Tricks & Performances](https://www.mpc-forums.com/viewtopic.php?t=216161)
- [MPC-Forums: Force Setup for Live performance (tutorial)](https://www.mpc-forums.com/viewtopic.php?f=49&t=217026): estructura por energía (intro, build-up, drop, outro), colores y macros.
- [Video: mapear XYFX (Beat Repeat) a perillas, pads y crossfader](https://www.youtube.com/watch?v=1i4bHpOevpg)
- [Video de plantilla de ED Miles](https://www.mpc-forums.com/viewtopic.php?f=49&t=215666) · [SnowMetal: crear plantilla](https://www.youtube.com/watch?v=AvW2rOT_ZEE)

## 3. Herramientas de DJ que ya trae el Force (manual v3.7)

| Herramienta | Qué hace | Cómo se usa en vivo |
|---|---|---|
| **TouchFX** (insert sobre una salida, p. 382) | Tira táctil con **Manual Filter, Beat Sync Filter, Beat Sync Delay, Beat Repeat, Tape Stop, Phaser, Comb Filter, Washout, Granulator, Manual Flanger**, con Attack/Release y bloqueo Wet/Dry | Ponlo en **Output 1/2** (el máster): es tu "caja de efectos de DJ" |
| **XYFX** (p. 276) | Efecto XY sobre una pista o **Output 1/2 o 3/4**, con Latch, Attack, Release y Wet/Dry | Filtro y efectos de dos ejes con un dedo; Latch para dejarlo fijo |
| **AIR Kill EQ** | Cortes de graves, medios y agudos | Macros `[T]` en Pad Grid: el "kill" de un mixer DJ |
| **AIR Half Speed** | Versión a media velocidad, con HPF/LPF y fades | *Drop* a mitad de tiempo |
| **AIR Stutter / Filter Gate / Freq Shift** | Glitch, gate rítmico, desplazamiento de frecuencia | Builds y tensiones |
| **Crossfader con 16 escenas** | Cada escena mueve varios parámetros | Escena "Build", escena "Dub", escena "A↔B" |
| **Snapshot de fila** | La fila recupera el estado de todos los parámetros | **El drop "resetea" todo solo** al lanzarse |
| **Follow Action + Action Time** | La fila avanza sola después de N compases | El build de 8 compases cae solo en el drop |
| **Envelope Follower** (16) | Una pista mueve parámetros de otra | Sidechain y ducking sin compresor |
| **Legato** | El clip nuevo sigue la posición del anterior | Variaciones sin perder la frase |
| **Looper + Resample** | Graba la salida del Force y la convierte en clip | Capturar un momento del set y reusarlo |
| **Racks de fábrica** | `DJ Master Channel`, `DJ Comb`, `Repeat Stop Washout/Delay`, `Crossover Phasor Delay`, `Sweeper`, `Infinity` | Cárgalos desde la carpeta Akai en Inserts y estudia sus perillas (doc 01) |

**Lo que el Force hace distinto a un controlador de DJ común:** combina en un solo equipo las **16 escenas de crossfader**, los **snapshots por fila**, el **XY Pad con columnas, filas y cuadrantes**, las **macros multi-destino con Flip y Control Input** y los **envelope followers**. Por separado no todas son exclusivas de Akai, pero juntas, en un aparato standalone, son su ventaja.

## 4. Recetas de transición (para armar en tu plantilla)

1. **Build → Drop automático**
   - Fila *BUILD* con **Follow Action = To Next** y **Action Time 8:0:0**.
   - Durante el build, la **escena 3 del crossfader** sube el HPF del bus de batería y bajo, y el send de reverb.
   - La fila *DROP* tiene un **Snapshot** con el filtro abierto y la reverb en 0.
   - Resultado: el drop cae en el compás exacto y limpio.
2. **Tape Stop → silencio → drop:** TouchFX **Tape Stop** en el máster en modo momentáneo. Lanzas la fila del drop con quantize de 1 compás y sueltas la tira.
3. **Kill de graves en el último compás:** pad `[T]` con Kill EQ low en los buses de bajo y bombo. Lo sueltas en el 1 del drop.
4. **Roll de beat repeat:** pads ¼ → ⅛ → 1/16 → 1/32 `[M][T]`, como el rack de fábrica `Repeat Stop`. Al soltar, entra el drop.
5. **Drop a media velocidad:** pad `[T]` que enciende **AIR Half Speed** en el máster durante 4 compases. Funciona como un "breakdown" pesado.
6. **Salida con Washout:** perilla Q8 `Wash Out [M]` (filtro + feedback + reverb) o TouchFX **Washout**, y lanzas la fila de *SALIDA* del tema.
7. **Ducking por voz:** Envelope Follower con la voz como fuente y el volumen de las texturas con Flip. Kasur canta y el colchón se aparta solo.
8. **Remix con stems:** separa una canción en 4 stems con MPC Stems, cárgalos en 4 pistas y mézclalos con el crossfader A/B y los Kill EQ.

Estas recetas usan funciones verificadas en el manual, pero **están sin probar en el equipo**. Ensáyalas antes del show.
