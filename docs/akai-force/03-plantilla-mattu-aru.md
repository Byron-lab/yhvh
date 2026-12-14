# 03 · Plantilla Force para Mattú Arú (Arutrónica / KÁSHI Live)

Aplica lo aprendido en los docs [01](01-lo-que-revelan-los-archivos-de-fabrica.md) y [02](02-sesion-escenas-luces-y-vivo.md) a nuestra forma de crear: cantos *nampet* + electrónica. Es una **propuesta para armar en el Force** y guardarla como plantilla de usuario. No es un archivo listo para cargar.

## 1. Pistas (columnas) y colores

| Col | Pista | Tipo | Color | Notas |
|---|---|---|---|---|
| 1 | **VOZ nampet** (stems de Kasur) | Audio | 🟡 amarillo | **Exclude from row launch**: la voz manda y no se corta al cambiar de escena |
| 2 | **VOZ chops** (frases cortadas) | Drum/Keygroup | 🟠 naranja | One-shots, launch quantize 1/4 |
| 3 | **Percusión base** | Drum | 🔴 rojo | Clips de 1 o 4 compases |
| 4 | **Percusión orgánica** (tambor, shakers, semillas) | Drum | 🟥 rosa | Lado **A** del crossfader |
| 5 | **Bajo / sub** | Plugin o Keygroup | 🟣 morado | Pocas notas: tónica, 5ª, 7ª (como los arps de Akai) |
| 6 | **Armonía / pad** | Plugin | 🔵 azul | Progresiones en **pentatónica menor** (modo Progressions) |
| 7 | **Texturas de campo** (lluvia, aves, río) | Audio | 🟢 verde | Lado **B** del crossfader |
| 8 | **FX / transiciones** (risers, impactos) | Audio | ⚪ blanco | Launch mode *Trigger* |

Retornos: **R1 = Reverb** (rack tipo `Reverb - Basic Large`: Autopan → Reverb → Compresor), **R2 = Dub Delay** (Delay → Tape Delay → Compresor).

## 2. Filas (escenas) = forma de cada tema

Cada tema ocupa un **bloque de 8 filas**, siempre en el mismo orden, para que el cuerpo lo memorice:

```
Fila 1  ESPACIO     solo texturas + voz (sin pulso)
Fila 2  LLAMADO     entra percusión orgánica
Fila 3  PULSO       percusión base + bajo
Fila 4  CANTO A     armonía + voz completa
Fila 5  CANTO B     variación (chops de voz, otro patrón)
Fila 6  RITO/PICO   todo + FX
Fila 7  QUIEBRE     corte: solo voz + Wash Out
Fila 8  SALIDA      texturas, enlace al siguiente tema (cambio de tempo de fila)
```
- **Follow Actions** de fila (3.5+) para los tramos fijos (Espacio → Llamado). Las filas de pico se disparan **a mano**.
- Usa el **tempo por fila** en la fila 8 para pasar al BPM del tema siguiente.
- Intensidad visual: los colores de las filas 1–2 apagados y de la 6 encendidos. La matriz muestra el arco de energía.

## 3. Las 8 perillas maestras (Q-Link, modo Project)

Siguiendo la plantilla de Akai: color → tiempo → espacio, con rangos limitados y la convención `[M]`, `[T]` y `[Tr]`:

| Q | Nombre | Destinos (macro) | Truco de fábrica que imita |
|---|---|---|---|
| Q1 | `Selva Filter` | **Bipolar**: izquierda = LPF en el bus de batería y bajo, derecha = HPF | `DJ Comb` (perilla partida) |
| Q2 | `Voz Espacio` | Send R1 de la voz 0→0.50 + tiempo de reverb 0.3→0.8 | rangos limitados |
| Q3 | `Voz Eco` | Send R2 0→0.50 + feedback 0.2→0.6 | `Delay Mix 0→0.50` |
| Q4 | `Tierra` | Drive en el bajo 0→0.4 + subida de graves (EQ low) | `Amp Drive` |
| Q5 | `Lluvia` | Volumen de la pista 7 + ancho estéreo | `Stereo Width` |
| Q6 | `Dull` | EQ high **1→0.5 invertido** en el máster (más perilla = más oscuro) | `Lo-Fi Basic · Dull` |
| Q7 | `Infinity [M]` | Enciende la reverb, tiempo 0→1 y filtro 0→0.4, en el bus de voz | `Infinity` |
| Q8 | `Wash Out [M]` | Filtro + feedback + reverb a la vez en el máster | `Repeat Stop Washout` |

## 4. Pad Grid (KNOBS + LAUNCH): botonera de rito

Pads de abajo para efectos y pads de arriba para seguir lanzando clips:

| Pad | Acción | Tipo |
|---|---|---|
| 1–4 | **Beat Repeat ¼, ⅛, 1/16, 1/32** sobre la percusión | `[M][T]` |
| 5–6 | **Turntable Slow / Fast** (frenado) | `[M][T]` |
| 7 | **Mute percusión** (pistas 3+4) | `[T]` |
| 8 | **Solo voz** (silencia todo menos 1+7) | `[M]`, para el "quiebre" |
| 9–12 | **Snapshots de color** del bus de voz: limpio / radio / lo-fi / tape | `[Tr]` (como `Lo-Fi Madness`) |
| 13–16 | **Vocales** del Talk Box sobre el pad armónico (AA, EE, OH, OU) | `[M][T]` (como `Vowels`) |

## 5. Crossfader

- **A** = percusión orgánica (pista 4). **B** = texturas de campo (pista 7) + retornos húmedos.
- Para que quede grabado en el Arranger, crea además una **macro `XF`** que mueva el volumen de 4 y 7 en sentidos opuestos. Así el gesto queda como automatización.

## 6. Racks de canal sugeridos (orden Akai)

- **Voz nampet:** Para EQ (low cut) → Compressor → Vocal Doubler (sutil) → Delay. *Sin* Vocal Tuner: no hay que afinar el canto tradicional.
- **Bajo:** Noise Gate → Tube Drive → Para EQ → Compressor (`D.I. Bass`).
- **Percusión orgánica:** Compressor → Transient → Para EQ (`Natural Kit`).
- **Máster:** Para EQ → Compressor → Tube Drive → Maximizer (`Basic Channel Strip`), con Q8 "Limiting" en un rango invertido.

## 7. Flujo de creación (estudio → vivo)

1. **Captura**: carga stems de voz en la pista 1 y córtalos en la 2. Graba las ideas en clips de **1 o 4 compases**.
2. **Forma**: llena las 8 filas del tema siguiendo el esquema del punto 2.
3. **Gesto**: ensaya las macros Q1–Q8 y la botonera hasta que salgan sin mirar.
4. **Arreglo**: graba la interpretación en el **Arranger** para tener versión fija y stems.
5. **Exportación**: exporta stems para la mezcla en Dolby Atmos/E4L. El Force entrega estéreo; la espacialización sigue en Envelop for Live.
6. **Plantilla**: guarda el proyecto vacío (pistas, racks, macros y colores) como **plantilla de usuario**. Cada tema nuevo empieza de ahí.

## 8. Para repetir este análisis con tu Force

En el Force (o en una SD), copia los racks y proyectos de fábrica a una computadora y ejecuta:

```bash
python3 tools/akai-force/leer_xfx.py "/ruta/a/FX Racks" --macros
python3 tools/akai-force/analizar_progresiones_arps.py /ruta/Progressions /ruta/Arp\ Patterns
```
Así ves las macros de cualquier rack que te guste, incluidos los de expansiones compradas, y copias su lógica.
