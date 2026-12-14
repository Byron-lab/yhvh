# 01 · Lo que revelan los archivos de fábrica de Akai

Esta parte no viene de opiniones de foros. Viene de **abrir y decodificar los archivos que diseñaron los sound designers de Akai/AIR**: 95 racks de efectos (`.xfx`), 54 progresiones de acordes (`.progression`) y 80 patrones de arpegio (`.mid`). Son el contenido que trae el Force/MPC de fábrica. Los tomé del repositorio público [TheKikGen/MPC-LiveXplore](https://github.com/TheKikGen/MPC-LiveXplore) (carpeta `assets/`). Los datos crudos están en [`datos/`](datos/) y las herramientas para repetir el análisis con los archivos de tu propio Force están en [`/tools/akai-force/`](../../tools/akai-force/).

> Los archivos originales de Akai **no** están en este repositorio, por derechos. Lo que hay es el análisis: las cadenas, los mapeos y las estadísticas.

---

## 1. Cómo arma Akai un rack de efectos

### Regla 1: cuatro slots y un orden fijo
Todos los racks usan **4 inserts como máximo**, y el orden se repite según la función:

| Función | Orden típico de Akai | Ejemplo real |
|---|---|---|
| Canal (voz, bajo, guitarra) | **limpiar → controlar → color → espacio** | `Basic Vocal`: Para EQ → Compressor → Delay → Reverb |
| Bajo | **Noise Gate → Tube Drive → EQ → Compresor** | `D.I. Bass`, `Modern Stack` |
| Batería | **Compresor → Transient** (pegada) o **emulación vintage → Lo-Fi → EQ** (carácter) | `Natural Kit`, `Old Drums` (SP1200 → Lo-Fi → EQ) |
| Retorno (bus FX) | **efecto → compresor al final** | `Delay - Dub Delay`: Delay → Tape Delay → Compressor |
| Máster | **EQ → Compresor → (saturación/transiente) → Maximizer** | `Master Buss HipHop`, `Channel Smash` |
| Performance | **filtro/modulación → efecto rítmico → delay/reverb** | `Sweeper`: HP Filter Sweep → Freq Shift → Filter Gate → Delay |

**Lección:** el **compresor va al final en los retornos**, para que las colas de delay/reverb no se disparen en vivo. En los canales va al principio o en el medio. El **Maximizer va solo en el máster**.

### Regla 2: inserts apagados a propósito
Muchos racks traen inserts **en bypass** (por ejemplo `Infinity`: Reverb (off) → Filter (off)). No es un error: **una perilla los enciende**. El efecto no gasta CPU ni colorea el sonido hasta que lo llamas.

---

## 2. Cómo programan las perillas: el lenguaje de macros de Akai

Los racks nuevos (formato JSON) guardan un bloque `qlinkFXRackMode` con las **8 perillas Q-Link**. Cada perilla tiene nombre, valor inicial, si es momentánea y **una lista de destinos**. Cada destino lleva su rango de salida, su rango de entrada y su comportamiento. Decodificado:

### 2.1 Convención de nombres (la usan en todos los racks)
| Sufijo en el nombre | Significado | Ajuste interno | Nombre en el Force (Q-Link Edit, manual v3.7 p. 284–285) |
|---|---|---|
| `[M]` | **Momentáneo**: vuelve al soltar | `momentary = 1/2` | botón **Momentary** (+ *Go to Minimum* / *Go to Previous*) |
| `[T]` | **Toggle**: conmuta on/off | `behaviour = 1` | selector **Toggle → Toggle** |
| `[Tr]` | **Trigger / snapshot**: salta a valores fijos | `behaviour = 2` | selector **Toggle → Trigger Max** (envía el máximo del rango; con un rango estrecho equivale a "saltar a un valor") |
| `[M][T]` | Mantener pulsado = efecto ON; soltar = OFF | ambos |

Los otros campos también existen en la pantalla: el rango de salida es **Parameter Range**, el rango invertido es el botón **Flip**, la zona activa de la perilla es **Control Input** (con curva Linear/Logarithmic/Exponential) y los racks guardan sus perillas en el modo Q-Link **Track FX Rack** ("las asignaciones se guardan como parte del preset de FX Rack", p. 287). O sea: **todo lo que hacen los racks de fábrica lo puedes construir tú desde la pantalla**.

Usa esta misma convención en tus proyectos: al ver la pantalla en el escenario sabes al instante qué hace cada control.

### 2.2 Los 7 trucos de macro que usan los ingenieros

1. **Una perilla, varios destinos (macro de "escena").**
   `Infinity` · Q1 "Infinity" enciende la Reverb, sube su tiempo de 0→1, **enciende** el filtro y abre su corte de 0→0.40. Es un solo gesto para una transición completa.

2. **Rango limitado = control "a prueba de errores".**
   Casi nunca abren un parámetro entero. `Spring Reverb` va de 0→0.50. `Delay Mix` va de 0→0.50. `Pumper Rate` va de 0.03→0.52. `Amp Tone` va de 0.50→1.0. **El rango útil cabe en el giro completo**, así que en vivo no te pasas.

3. **Rango invertido (botón Flip).**
   `Lo-Fi Basic` · "Dull": EQ high de **0.50→0** (girar a la derecha *quita* agudos). "Limit": Maximizer de **1.0→0.60**. La perilla siempre significa "más efecto" hacia la derecha, aunque internamente el parámetro baje.

4. **Perilla partida en dos zonas (filtro DJ bipolar; campo Control Input).**
   `DJ Comb` · "Filter [M]": en la mitad izquierda de la perilla (0–0.50) mueve un **pasa-bajos**. En la mitad derecha (0.50–1.0) mueve un **pasa-altos**. En el centro no se oye ningún filtro. Cada mitad además enciende su propio insert.

5. **Perillas como botones de snapshot (Trigger Max con rangos estrechos).**
   `Lo-Fi Madness` · Q2–Q5 "Preset 1–4 [Tr]": cada uno **salta a 15 valores** del Lo-Fi a la vez (bits, sample rate, ruido, etc.). Q6 "Preset Off" lo apaga. Es una forma de tener "presets" en vivo sin cargar nada.

6. **Beat-repeat por división (botonera rítmica).**
   `Repeat Stop Delay/Washout`: Q1–Q4 = **Beat Repeat ¼, ⅛, 1/16, 1/32 [M][T]**. Cada uno enciende el XYFX y fija la división. Q5–Q6 = **Turntable Fast/Slow** (frenado de vinilo). Q7–Q8 = **Delay ⅛ / 1/16 [M]** o **Wash Out** (filtro + reverb + feedback a la vez).

7. **Perilla de "vocal" como teclas.**
   `Vowels` (Talk Box): Q1–Q8 = **AA, AE, EE, EH, UH, OH, AU, OU [M][T]**. Cada una enciende el efecto y fija la vocal (0.09 a 0.86). Con el *Pad Grid* esto se toca como un instrumento.

### 2.3 Plantilla de 8 perillas que se repite en Akai
En los racks de canal el patrón es casi siempre el mismo:

```
Q1-Q2  Color/fuente   (Drive, Tone / Compresión / Chorus)
Q3-Q5  Tiempo         (Delay Mix, Delay Feedback, Delay Time)
Q6-Q8  Espacio/EQ     (Reverb Mix, Reverb Time, Reverb High Cut  ó  EQ Low/High)
```
Y en los de **performance**: **Q1–Q3 = Kill EQ Low/Mid/High [T]**, **Q5–Q6 = encendido de efectos [T]**, **Q7–Q8 = cantidad/feedback**. (`Crossover Phasor Delay`, `DJ Master Channel`)

Listado completo: [`datos/racks-fabrica-cadenas-y-macros.txt`](datos/racks-fabrica-cadenas-y-macros.txt).

---

## 3. Arpegios de fábrica: largo y forma

80 patrones (38 de acordes, 18 melódicos, 24 de bajo):

| Largo | Cantidad |
|---|---|
| **4 compases** | 43 (54%) |
| **1 compás** | 28 (35%) |
| 2, 3 o 5 compases | 9 |

- **Bajos**: pocas notas (mediana de 13 por patrón; 20 de los 24 tienen 18 o menos) y casi siempre solo tónica, octava, 5ª y 7ª menor (`[0, 7, 10]`, `[0, 12]`). **El groove lo pone el ritmo, no las notas.**
- **Acordes**: muchas más notas (mediana de unas 45, hasta 108) y **velocidades dinámicas** (rangos como 24–86 o 47–127 en un mismo patrón). La expresión está en la velocidad.
- **Lección para la matriz:** los clips viven en **1 o 4 compases**. Así cualquier clip de una fila cae en fase con cualquier otro.

## 4. Progresiones de fábrica

- **34 de 16 acordes y 16 de 8.** Akai piensa en bloques de **8/16**, que encajan con la cuadrícula de 8 pads × 2 filas del modo Progressions.
- La mayoría están en **Do** (mayor o menor natural): se transportan con `rootNote`.
- Hay escalas **Pentatónica menor** (`Godly`, `House 3`), útiles para material modal o pentatónico como el de los cantos *nampet*.
- Las "Keys Jazz" usan escala **Chromatic** para permitir dominantes alterados (7b9b13, 13).

Listado: [`datos/progresiones-y-arpegios-fabrica.txt`](datos/progresiones-y-arpegios-fabrica.txt).
