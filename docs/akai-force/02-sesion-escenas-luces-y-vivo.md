# 02 · Sesión, escenas, luces y vivo en el Force

**Verificado con el manual oficial *Force User Guide v3.7*** (los números de página corresponden a esa versión). Al final se añaden fuentes de la comunidad para lo que el manual no cubre.

## 1. La matriz 8×8 (Launch Mode p. 53 · Clip Matrix Mode p. 117–121)

- **Columnas = pistas**, **filas = escenas (rows)**. **Matrix** muestra la vista general en pantalla. **Navigate** mueve el bloque 8×8 visible; con **Shift + flechas** salta de 8 en 8.
- **Mantener pulsado** Launch, Note o Step Seq muestra ese modo solo mientras lo sostienes.
- Lanzar un clip: tocar el pad. **Crear un clip**: Select + doble toque en un pad vacío. **Copiar**: mantener Copy, pad origen y pad destino. **Borrar**: Delete + pad.
- **Launch quantize rápido**: **Shift + Track Select**. Los valores están impresos bajo esos botones.
- **Launch Configuration** (**Shift + Launch/Config**):
  - *Default Length (Bars)*: largo de los clips nuevos. Usa **4** (ver doc 01).
  - *Quantization*: cuantización global de lanzamiento.
  - *Empty Slots*: **Dim** (los vacíos se ven tenues en el color de la pista) u **Off** (apagados).
  - *Tapping a clip selects it*: **desmárcalo en vivo**, así tocar un pad solo lanza el clip.
  - *Show arrangement in clip matrix*: añade arriba una **fila de arreglo** para volver al arreglo lineal pista por pista.
- **Clip Settings** (mantén el dedo sobre el clip en pantalla → *Settings*, p. 120):
  - *Name*, *Color* y *Launch Quantization* propia del clip.
  - *Launch Mode*: **Toggle** (un toque inicia, otro detiene) o **Trigger** (cada toque reinicia).
  - **Legato**: el clip nuevo arranca **en la misma posición** donde iba el anterior, en lugar de empezar desde el principio. Es clave para variaciones de voz y *fills* sin perder la frase.
- **Estados del clip** (p. 118): Stopped, Prepared to play, **Playing**, Prepared to stop (parpadea), Prepared to record, Recording, Overdubbing (parpadea) y Exiting recording.

## 2. Filas = forma de la canción (Edit Row / Row Settings, p. 118–119)

**Edit + botón Row Launch** (o mantener el dedo en el ícono de la fila en pantalla):
- **Insert** / **Insert 8**: inserta 1 u 8 filas vacías. 8 filas sirven como bloque de un tema.
- **Insert & Capture**: crea una fila nueva con **los clips que están sonando ahora**. Es la manera de "fotografiar" una escena improvisada.
- **Snapshot**: guarda en la fila **el estado de todos los parámetros automatizables**. Al lanzarla, vuelve ese estado (filtros, sends, macros). *Clear Snapshot* lo borra.
- Copy, Paste, Clear y Delete para filas enteras.

**Row Settings** (Edit Row → *Settings*):
- *Name* y *Color* de la fila. **Apply to Clips** pinta todos sus clips de ese color.
- **Set Tempo + Tempo**: la fila cambia el tempo al lanzarse. Con el tempo en **GBL** se ignora.
- **Follow Action** + **Action Time** (en Bars:Beats:Ticks):
  - *Go To Row* (a la fila que indiques)
  - *To Previous* / *To Previous or Last*
  - *To Next* (se detiene en la última) / *To Next or First* (cicla)
  - *To Previously Playing*
  - *To Random (Include This)* / *To Random (Exclude This)*
  - *Back to Arrange*
  - *Stop*
  - *Apply to All Rows* y *Clear All*.

**Ideas de uso:**
- *To Random (Exclude This)* entre 4 filas de percusión da variación infinita sin repetir.
- *Go To Row* sirve para volver a un estribillo.
- *Back to Arrange* cierra una improvisación y regresa a la versión fija.

## 3. Pistas (Track settings, p. 66)

- **Row Launch → Exclude from row launch**: la pista no cambia al lanzar filas. Úsala para la voz o un drone que deba atravesar las escenas.
- Cada pista tiene un color. En **Preferences → Project Defaults** puedes fijar *Use Fixed Track/Row Color* y *Default Track/Row Color*.

## 4. Luces y colores

| Qué | Dónde | Opciones |
|---|---|---|
| Color de clip / fila / pista | Clip Settings · Row Settings · Track | Row → *Apply to Clips* |
| Slots vacíos | Launch Configuration → *Empty Slots* | Dim / Off |
| **Pads de instrumento** | **Pad Color Mode** (Menu, 2ª página, p. 345) | **Off**, **Classic Velocity** (rojo = fuerte, amarillo = suave), **Fixed**, **Off→Velocity**, **Dim→Velocity**, **Bright→Velocity** |
| Pads vacíos de un kit | Pad Color Mode → *Empty Pads* | off / dim / normal |
| Paleta por defecto | Pad Color Mode → **Make Default** | se aplica a todas las pistas del mismo tipo |
| XYFX | pantalla | **azul = efecto sincronizado al tempo**, **verde = manual** |

Trucos: **Shift + color** pinta todos los pads. **Shift + pad** muestra el color de ese pad.

**Convención recomendada** (propuesta propia, coherente con cómo Akai agrupa sus racks por familia): **un color por familia** (percusión, bajo, armonía, voz, texturas, FX) y **Dim→Velocity** en los kits, para que los pads se iluminen con la fuerza del golpe.

## 5. Perillas y macros: Q-Link Edit (p. 279–293)

Q-Link Edit es el antiguo modo "Macros/Knobs". Se entra con **Menu → Q-Link Edit**, o manteniendo **Knobs** y tocando *Q-Link Edit*. Tiene **5 tipos de control**:

### 5.1 Q-Links: modos de perilla (mantén **Knobs** para elegir)
| Modo | Qué controla |
|---|---|
| **Screen** | lo que muestra la pantalla actual |
| **Project 1–2** | **16 macros libres por proyecto**, con cualquier parámetro (pistas, pads, inserts, retornos, submix, máster). **Es el modo para tus macros de show** |
| **Track** | 16 parámetros de la pista actual |
| **Track FX Rack** | 16 parámetros de los inserts. **Se guardan con el FX Rack** (así están hechos los racks de fábrica) |
| **Pad Scene** | 16 parámetros del pad seleccionado; cambias de pad y mantienes el mapa |
| **Pad Parameter** | el mismo parámetro en los 16 pads (por ejemplo, el nivel de cada pad) |
| MIDI · Volume · Pan · Send 1–4 | fijos |

*Preferences → Project Defaults → Default Q-Link Mode* define con qué modo arranca el proyecto (por defecto Volume).

### 5.2 Aprender y editar una macro
1. Elige el control y toca **Learn** (amarillo). La OLED muestra "LEARNING…".
2. Mueve los parámetros en cualquier modo. **Cada parámetro que tocas se suma** a la macro.
3. En la flecha junto a Learn:
   - *Add* (sumar o reemplazar)
   - **Range** (aprende el rango moviendo el parámetro al mínimo y al máximo)
   - **Toggle**
   - **Trigger**
4. Vuelve a tocar Learn para fijar. **+** permite elegir el parámetro de una lista o **copiar otra macro** (*Copy Existing Macro*: Replace o Merge), incluso entre una perilla y el crossfader.
5. **Inspector** de cada destino:
   - **Flip** (invierte)
   - **Parameter Range** (mínimo y máximo)
   - **Control Input** (curva Linear/Log/Exp y qué porción del giro está activa: así se arma la perilla bipolar)
   - **Toggle: Off / Toggle / Trigger Max**
6. **Momentary**: vuelve al soltar. Con *Go to Minimum* va al mínimo; con *Go to Previous* vuelve al valor anterior.
7. El ícono de teclado sirve para **renombrar** la macro. Usa la convención `[M]`, `[T]` y `[Tr]` (doc 01).

### 5.3 XY Pad (4 pads asignables)
Se puede asignar **X, Y, columnas 1–8, filas 1–8 o los ejes de cada cuadrante**. Un solo XY puede ser 8 botones en columnas más 8 en filas. Tiene modo *Full Screen*.

### 5.4 Crossfader: 16 escenas
- **16 "crossfader scenes"**, cada una con varios parámetros.
- **Assign A mantenido + Assign B** pasa a la escena siguiente; al revés, a la anterior.
- Para aprender un parámetro, **con el transporte detenido**: mantén **Assign A** y mueve el parámetro (mínimo a la izquierda), o **Assign B** (invertido). **Edit + Assign A/B** abre la edición.
- Además existe la asignación clásica de pistas al grupo A o B (íconos A/B en el Channel Mixer). Su curva se ajusta con *Crossfader → Linear/Exponential/Logarithmic*.

### 5.5 Pad Grid
Bancos de macros en los pads, por ejemplo silenciar un grupo de pistas o encender y apagar inserts:
- **Knobs + Launch** → mitad clips / mitad macros.
- **Knobs + Notes** → mitad notas / mitad macros.
- **Knobs + Launch + Notes** → clips arriba; notas y macros abajo.

### 5.6 Envelope Follower / LFO (16)
Usa **el audio de una pista o de un pad** (o un LFO) para mover parámetros. Ajustes: Gain, Delay, Gate, Hyst, Attack y Decay. Punto de lectura: Input, Pre-Inserts o Post-Fader. Ejemplos: **la voz baja las texturas** (ducking), **el bombo bombea los pads** (sidechain).

## 6. XYFX (p. 276–278)
- **Shift + Navigate** o Menu → XYFX. Es un **insert** (ocupa uno de los 4 slots).
- *XYFX Location*: la pista actual o una salida principal (**Output 1/2 u Output 3/4**).
- **Latch** fija el punto al soltar.
- *Setup*: **Preset**, **Attack** (cuánto tarda en entrar), **Release** (cuánto tarda en salir) y **Wet/Dry**.

## 7. Efectos (p. 102–113)
- **4 inserts** en cada pad, keygroup, pista, submix, retorno y salida. **4 retornos** con 4 inserts cada uno.
- En la ventana Inserts: carpeta **Akai** = FX racks de fábrica, carpeta del medio = racks de usuario, disquete = **guardar FX rack**. *All On/All Off* apaga los 4 slots de golpe.
- Sampler y Looper también tienen 4 inserts, pero **se graban "impresos"** en el audio.

## 8. Arreglo, grabación y Looper
- **Arrange Mode** (p. 137–140): para grabar la performance, **Shift + REC** o mantener REC → **To Arrangement**, y luego lanzar clips y filas. Cada pista suena desde el **clip o desde el arreglo, nunca ambos**. **Back to Arrange** devuelve todo al arreglo. Hay **6 marcadores Locate** (Shift).
- **Retrospective Record** (Project Defaults, p. 86): configura **Shift + REC** para *capturar lo último que tocaste en MIDI aunque no estuvieras grabando*.
- **Record Configuration** (mantener REC → *Settings*, p. 121): *Write automation when recording*, *Record Launch*, *Record Arm Single/Multi* y **Fixed Length Recording**.
- **Looper** (p. 272): graba y superpone audio en vivo desde **Input 1,2** o **Resample**, con sync al transporte, largo en compases y *Export to Track/Pad*. Sirve para **grabar a Kasur en vivo y convertirlo en clip** dentro del show.
- **Main Mode → Launch Selected Clip During Playback** + **Legato**: insertar *fills* y variaciones sin cortar.

## 9. Plantillas y proyectos demo de Akai (p. 86–90)
- **Guardar plantilla**: en Save, marca **Save as Template**. Aparece en *Preferences → Project Load/Save → Template File*.
- **New Project Dialog** = **Demo/Template/Recent**. Al crear un proyecto puedes elegir **proyecto demo (varios géneros) hecho por Akai**, tu plantilla o un proyecto reciente.
- **Los demos de fábrica son la mejor "escuela de ingenieros" que existe, y ya están en tu Force.** Ábrelos, mira con Matrix y Q-Link Edit cómo organizan filas, colores y macros, y guárdalos con otro nombre en la SD para analizarlos.
- *New Project Behavior* / *User Auto Load File*: carga automática de tu plantilla o proyecto al encender.
- *Auto Save Enabled* + *Timeout*: actívalo en ensayos.

## 10. Advertencias de la comunidad (no están en el manual)
- Usuarios reportan que **los movimientos del crossfader no quedan grabados** en el arreglo. Con las **16 escenas de crossfader** (macros) es más probable que sí se graben, porque escriben parámetros automatizables. **Pruébalo** antes del show.
- Un usuario lo consideró poco fiable como centro único de un rig. **Ensaya con el proyecto final y lleva un respaldo** (stems en otro equipo).

---

### Fuentes
- **Akai Professional, *Force User Guide v3.7*** (PDF entregado por el usuario). También: [v3.5](https://cdn.inmusicbrands.com/Software/Force%20-%20User%20Guide%20-%20v3.5.pdf) · [v3.9](https://cdn.inmusicbrands.com/Software/15JM26PSBC/Force%20-%20User%20Guide%20-%20v3.9.pdf)
- [Notas de versión Force 3.5](https://cdn.inmusicbrands.com/Software/Force%203.5%20Firmware%20Update%20Release%20Notes.pdf) · [MusicRadar: 3.5](https://www.musicradar.com/music-tech/we-listened-to-the-community-and-this-release-is-our-answer-akai-drops-major-firmware-update-for-force-groovebox-with-stem-separation-and-plugin-support) · [Synthtopia: 3.0.5](https://synthtopia.com/?p=119406)
- [Sound On Sound: reseña](https://www.soundonsound.com/reviews/akai-force) · [Mixdown](https://mixdownmag.com.au/?p=73825) · [MPC-Forums (crossfader/arranger)](https://www.mpc-forums.com/viewtopic.php?p=1864990) · [MPC-Forums (follow actions)](https://www.mpc-forums.com/viewtopic.php?p=1896151)
- Proyectos comerciales: [Another Machines #01](https://anothermachines.gumroad.com/l/eaffx) · [#02](https://anothermachines.gumroad.com/l/qzytg) · [Wolfgang Grows](https://wolfganggrows.gumroad.com/l/ksyip) · [Maxipok](https://www.patreon.com/maxipokmusic/shop/akai-force-project-file-music-for-free-115406). Patrón común: un solo proyecto con muchas filas (17 a 31 escenas), y **cada canción es un bloque de filas**.
- Contenido de fábrica analizado: [TheKikGen/MPC-LiveXplore](https://github.com/TheKikGen/MPC-LiveXplore)
