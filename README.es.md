# Brick Mechanick

**Diseña máquinas de bloques que se mueven de verdad. Y luego encárgalas.**

[brickmechanick.com](https://brickmechanick.com)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · Español

Brick Mechanick es una skill de código abierto para agentes de IA. Describe una máquina o envía una foto. Tu agente la diseña con piezas reales compatibles con LEGO® Technic, añade piezas a medida impresas en 3D cuando hacen falta, recorre todo su movimiento en busca de choques y prepara el manual, las imágenes y el vídeo. Si te gusta el diseño, puedes pedirlo directamente en [UniMake](https://studio.unimake.ai) o acudir a un proveedor local de bloques de confianza. El proyecto permite diseñar y pedir tanto bloques como piezas impresas en 3D compatibles con ellos.

El diseño y las comprobaciones se hacen en tu propio ordenador, sin cuenta ni servicios en la nube.

![Una bicicleta de piñón fijo: la manivela mueve la rueda trasera](docs/fixie.webp)

*Bicicleta de piñón fijo, 106 piezas. Con una vuelta de manivela, la rueda trasera da una vuelta y media, hacia delante o hacia atrás.*

## Pruébala

Envía esto a tu agente:

```text
Usa https://github.com/oreasono/brick-mechanick para diseñar un puente levadizo de manivela.
```

**Funciona con** &nbsp; <a href="https://claude.ai"><img src="docs/agents/claude.svg" height="22" alt=""> Claude</a> &nbsp;&nbsp;&nbsp; <a href="https://chatgpt.com"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/agents/chatgpt-dark.svg"><img src="docs/agents/chatgpt.svg" height="22" alt=""></picture> ChatGPT</a> &nbsp;&nbsp;&nbsp; <a href="https://claude.com/claude-code"><img src="docs/agents/claude-code.svg" height="22" alt=""> Claude Code</a> &nbsp;&nbsp;&nbsp; <a href="https://github.com/openai/codex"><img src="docs/agents/codex.svg" height="22" alt=""> Codex</a>

También puedes pedirle:

- Enséñame cómo funciona la bicicleta de piñón fijo.
- Esta es una foto de mi excavadora. Haz una versión con el brazo móvil.
- Añade un motor y un mando a distancia a este modelo.
- Haz el manual en japonés y alemán.
- Comprueba si este diseño se puede pedir.

## De la idea a la máquina terminada

1. **Diseñar**: El agente estudia referencias, elige las piezas, diseña las que se imprimen en 3D y construye el modelo
2. **Comprobar**: Se revisan el encaje, el movimiento y los choques
3. **Motorizar** (solo los motorizados): El agente calcula cuánto debe moverse cada parte y qué motor puede hacerlo, y luego añade y revisa el cableado y el programa
4. **Presentar**: Se preparan el manual, las imágenes y el vídeo
5. **Pedir** (opcional): Cada pieza y cada color se comparan con el catálogo de fábrica de UniMake, y las piezas impresas en 3D van en el mismo pedido. Confirmas y pagas en UniMake
6. **Montar**: Alguien lo monta con piezas reales y comparte fotos

Las máquinas de manivela se saltan el paso del motor. La lista usa referencias estándar, así que también puedes comprar los bloques en cualquier tienda.

## Mecanismos listos para usar

No hace falta empezar de cero. La biblioteca tiene 31 mecanismos que tu agente puede incorporar tal cual, o desmontar y modificar. Cada uno incluye un modelo editable, su movimiento, por dónde accionarlo y cuánto, sus puntos de fijación y la lista de piezas.

| <a href="library/flat-six-engine/README.md"><img src="library/flat-six-engine/preview.webp" width="260" alt="Motor bóxer de seis cilindros"></a><br>Motor bóxer de seis cilindros | <a href="library/pantograph/README.md"><img src="library/pantograph/preview.webp" width="260" alt="Pantógrafo plegable"></a><br>Pantógrafo plegable | <a href="library/walking-leg/README.md"><img src="library/walking-leg/preview.webp" width="260" alt="Pata caminante"></a><br>Pata caminante |
|:---:|:---:|:---:|
| <a href="library/gripper/README.md"><img src="library/gripper/preview.webp" width="260" alt="Pinza de dos dedos"></a><br>Pinza de dos dedos | <a href="library/motor-steering/README.md"><img src="library/motor-steering/preview.webp" width="260" alt="Dirección motorizada"></a><br>Dirección motorizada | <a href="library/crawler-track/README.md"><img src="library/crawler-track/preview.webp" width="260" alt="Oruga"></a><br>Oruga |

**[Ver los 31 mecanismos (en inglés)](library/README.md)**

Motores y transmisiones, elevación y brazos, puertas y plataformas, ruedas y patas, pinzas y cabezales de trabajo, rotores. La biblioteca sigue creciendo.

Prueba con: «Pon el motor bóxer en este coche y conéctalo a las ruedas traseras».

## Casos de diseño

Dos máquinas completas para abrir, modificar o aprovechar sus mecanismos. Cada una indica hasta dónde ha llegado: comprobada, motorizada, pedida, montada.

| <a href="examples/fixie/README.md"><img src="examples/fixie/images/cover.webp" width="390" alt="Bicicleta de piñón fijo, 106 piezas, a mano"></a><br>Bicicleta de piñón fijo, 106 piezas, a mano | <a href="examples/cybertruck-rc/README.md"><img src="examples/cybertruck-rc/preview.webp" width="390" alt="Cybertruck teledirigido, 1787 piezas, tres motores"></a><br>Cybertruck teledirigido, 1787 piezas, tres motores |
|:---:|:---:|

**[Abrir los casos de diseño (en inglés)](examples/README.md)**

## Motores y electrónica

Dile a tu agente qué quieres que se mueva. Compara el movimiento con los motores de la biblioteca de electrónica, te dice cuáles sirven y explica por qué los demás no. Incluye LEGO Powered Up y otros motores que se unen directamente a los bloques, y CyberBrick, que va en soportes impresos en 3D, con las tiendas donde comprarlos. Primero, los bloques: solo se imprime lo que ellos no pueden hacer.

**[Ver los motores y hubs (en inglés)](electronics/README.md)**

Por ejemplo: «Abre y cierra la pinza con un motor».

## Qué incluye

**Diseño**

| Herramienta | Qué hace |
|---|---|
| Comparación con el original | Compara el modelo con fotos y planos desde el mismo ángulo |
| Ahorro de piezas | Busca zonas donde bastarían menos piezas y más grandes |
| Plan de fabricación | Prepara una versión con piezas impresas en 3D, otra sin ellas, o ambas |
| Elección del motor | Busca motores capaces de hacer el movimiento y explica por qué otros no sirven |
| Piezas impresas en 3D | Diseña piezas a medida que encajan con los bloques y las guarda en STL |

**Comprobaciones**

| Herramienta | Qué hace |
|---|---|
| Montaje | Detecta solapamientos, piezas sueltas y pines o ejes mal encajados |
| Movimiento | Sigue engranajes, articulaciones y bielas en todo su recorrido |
| Choques | Busca piezas que se atraviesen en cada posición del movimiento |
| Electricidad | Revisa la alimentación, los puertos, el cableado y las cargas declaradas |
| Programa | Revisa el código de Pybricks para tu hub y los ajustes y programas de CyberBrick, sin conectar nada |
| Conducción | Compara las órdenes del mando con el movimiento de las ruedas y del vehículo |
| Pedido | Compara cada pieza y cada color con el catálogo de fábrica de UniMake |

**Para enseñar y compartir**

| Herramienta | Qué produce |
|---|---|
| Manuales | Instrucciones de montaje paso a paso en varios idiomas, con las piezas de cada paso |
| Vídeo | Mecanismos sueltos en movimiento, la máquina completa en movimiento y clips ya editados |
| Imágenes | Portadas, vistas desde todos los lados, primeros planos y vistas transparentes |
| Renderizado de alta calidad | Imágenes y vídeos con trazado de rayos mediante Mitsuba 3. Usa Metal en Mac, CUDA en tarjetas NVIDIA y el procesador en los demás equipos |
| Visor de movimiento | Una página sin conexión donde accionas tú mismo el mecanismo |
| Modelo y lista de piezas | Un archivo LDraw editable (`.mpd`) y una lista con números de pieza y colores |

## Agradecimientos

**Proyectos de código abierto**

| Proyecto | Qué hace aquí | Licencia |
|---|---|---|
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | Revisa el montaje | AGPL-3.0, documentación CC BY-SA 4.0 |
| [ldraw-mecha](https://github.com/anteloc/ldraw-mecha) | Describe mecanismos y movimientos | AGPL-3.0, documentación CC BY-SA 4.0 |
| [ldraw-mujoco](https://github.com/anteloc/ldraw-mujoco) | Comprueba choques y física | AGPL-3.0 |
| [ldraw-xray](https://github.com/anteloc/ldraw-xray) | Muestra el interior de los conjuntos | AGPL-3.0 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | Motor de física | Apache-2.0 |
| [LDraw Parts Library](https://library.ldraw.org/) | Forma de las piezas | CC BY 2.0 y CC BY 4.0 |
| LDCad shadow library | Puntos de conexión de las piezas | CC BY-SA 4.0 |
| [pybricks](https://pypi.org/project/pybricks/) y [pybricksdev](https://github.com/pybricks/pybricksdev) | Revisan y compilan los programas del hub | MIT |
| [three.js](https://github.com/mrdoob/three.js) | Visor de movimiento | MIT |
| [Playwright](https://github.com/microsoft/playwright) | Captura imágenes y fotogramas desde el navegador | Apache-2.0 |
| [FFmpeg](https://ffmpeg.org/) | Codifica los vídeos | LGPL-2.1, algunas partes GPL-2.0 |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) | Imágenes y vídeos con trazado de rayos | BSD-3-Clause |
| [LobeHub Icons](https://github.com/lobehub/lobe-icons) | Iconos de los agentes | MIT |

**Productos y servicios comerciales**

- [UniMake](https://studio.unimake.ai): gestiona los pedidos y ofrece estudio 3D en línea y catálogo de fábrica
- [Buzee](https://buzee.io): kits de bloques personalizados para equipos, desde una sola caja
- [Claude](https://claude.ai) y [ChatGPT](https://chatgpt.com), incluidos [Claude Code](https://claude.com/claude-code) y [Codex](https://github.com/openai/codex): los agentes para los que está pensada esta skill
- [LEGO Powered Up](https://www.lego.com/themes/powered-up/about) y [CyberBrick](https://eu.store.bambulab.com/collections/cyberbrick): los motores y hubs de la biblioteca de electrónica
- [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page): abre y edita los modelos exportados

## Colaborar

Lo más útil son las fotos y notas de montajes reales. Muestran con qué fuerza encajan las piezas, cuánta fricción hay y cómo responde un motor con carga. También ayudan los mecanismos que hacen fallar una comprobación y los avisos de piezas con conexiones incorrectas o ausentes. Los montajes fallidos son bienvenidos.

## El nombre

*Mechanick* es una grafía inglesa antigua de «mechanic» (mecánico). Joseph Moxon la usó en el siglo XVII en el título de su manual de oficios, *Mechanick Exercises*.

## Licencia

El código se publica bajo [AGPL-3.0](LICENSE) y la documentación bajo [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Los mecanismos y los casos de diseño son de [oreasono](https://github.com/oreasono), también bajo CC BY-SA 4.0.

LEGO® y TECHNIC son marcas del Grupo LEGO, que no patrocina, autoriza ni respalda este proyecto.
