# Label Studio

<b>🇪🇸 Español</b> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.en.md">🇬🇧 English</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.fr.md">🇫🇷 Français</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.it.md">🇮🇹 Italiano</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.de.md">🇩🇪 Deutsch</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.pt.md">🇵🇹 Português</a>

Diseña e imprime etiquetas en una **DYMO LabelWriter** desde Home Assistant, ya esté conectada por **USB** o en la **red** (por ejemplo, con un *DYMO LabelWriter Print Server*).

## Requisitos

- Home Assistant **OS** o **Supervised** (los complementos no están en las instalaciones Container ni Core).
- Una DYMO **LabelWriter de la serie 400 o 450**. La 4XL y la serie 550 usan otro cabezal o protocolo y no son compatibles.
- Conexión a la impresora por **USB**, o por **red** mediante un print server que la publique en el puerto 9100 (raw/AppSocket).
- Para los botones de impresión en Home Assistant: un **broker MQTT** y la integración MQTT. Si tienes el complemento **Mosquitto broker**, se usa solo.

## Primeros pasos

1. Conecta la LabelWriter (por USB, o enchúfala a tu print server de red) y arranca este complemento.
2. Abre **Label Studio** en la barra lateral.
3. Pulsa la **rueda dentada** arriba a la derecha. En **Conexión** elige cómo llegas a la impresora (ver abajo), marca los tamaños de etiqueta que usas y elige el que será por defecto. Guarda.
4. Escribe un texto, mira la vista previa y pulsa **Imprimir**.

La pantalla sigue el tema de tu Home Assistant, incluido el modo oscuro.

## 🖨️ Cómo conectas la impresora

En **Ajustes de impresora → Conexión** eliges una de tres:

| Conexión | Cuándo usarla |
|---|---|
| **USB directa** | La DYMO está enchufada por USB a tu Home Assistant. Es lo normal. |
| **Red (print server)** | La DYMO está en la red detrás de un print server (p. ej. **DYMO LabelWriter Print Server**), una caja o un router con puerto USB. |
| **CUPS** | Imprimes a través de una cola de CUPS ya configurada. |

### Impresora en la red (DYMO LabelWriter Print Server)

Si tu DYMO cuelga de un **DYMO LabelWriter Print Server** (o de otro servidor de impresión), el complemento le manda las etiquetas por **TCP en bruto al puerto 9100** (AppSocket/JetDirect), que es como imprime ese aparato.

1. Averigua la **IP** del print server (la que le diste al configurarlo; conviene que sea **fija**, para que no cambie).
2. En **Conexión** elige **Red (print server)**.
3. Escribe la **dirección IP** de la impresora y deja el **puerto** en **9100**.
4. Guarda e imprime una etiqueta de prueba.

> La impresora de la red ya está compartida por su propio servidor, así que la opción «Compartir esta impresora en la red» (más abajo) solo aparece con la conexión **USB directa**.

## Diseñar una etiqueta

- **Texto:** una línea por fila. Las líneas largas se parten y el texto se agranda hasta donde cabe. Las palabras demasiado largas se dividen por sílabas; elige el idioma de **división de palabras** según tu texto.
- **Fuente, grosor y alineación:** Roboto, Roboto Condensed (cabe más texto), DejaVu Sans, DejaVu Serif o DejaVu Sans Mono; negrita o normal; a la izquierda, centro o derecha.
- **Tamaño del texto:** *Auto* lo hace tan grande como quepa. Si eliges un tamaño en puntos, solo se reduce cuando no cabe.
- **Imagen:** *Ninguna*, *Icono* o *Código QR* (una etiqueta lleva una imagen como mucho).
  - Iconos: busca entre todos los [Material Design Icons](https://pictogrammers.com/library/mdi/) por su nombre, escribe `mdi:nombre` o pega un emoji.
  - Códigos QR: cualquier texto o URL.
  - **Posición** coloca la imagen a la izquierda, derecha, arriba o abajo del texto; **Tamaño** la escala.
- **Fecha:** ninguna, *Hoy, al imprimir* (se rellena en el momento) o una fecha fija, con el formato que elijas.
- **Avanzado:** márgenes del icono y del texto y el hueco entre ambos, en mm.

### Plantillas de Home Assistant

El texto y los QR admiten [plantillas de Home Assistant](https://www.home-assistant.io/docs/configuration/templating/). Se rellenan al imprimir —también desde un botón o una automatización— y la vista previa enseña el resultado. Por ejemplo:

| Plantilla | Imprime |
|---|---|
| `{{ now().strftime('%d-%m-%Y') }}` | la fecha de hoy |
| `{{ now().strftime('%H:%M') }}` | la hora actual |
| `{{ (now() + timedelta(days=3)).strftime('%d-%m') }}` | una fecha dentro de 3 días |
| `{{ states('sensor.temperatura_congelador') }}` | el estado de una entidad |

Pulsa **Usar plantillas de Home Assistant** bajo el campo de texto para ver estos ejemplos.

## Tamaños, favoritos y corrección de impresión

Están los 55 tamaños del driver LabelWriter 400/450 de DYMO. En **Ajustes de impresora → Tamaños de etiqueta**:

- **Marca tus favoritos.** Solo los favoritos aparecen en la pantalla de etiquetas y se ofrecen a los equipos cuando compartes la impresora.
- **Etiqueta por defecto:** con la que arranca la pantalla y la preseleccionada al imprimir desde la red.
- **Corrección de impresión:** si un tamaño sale descentrado, corrígelo por etiqueta, en mm. Horizontal **+** mueve la impresión a la derecha; vertical **−** la sube. Ejemplo: si las 11354 salen 2 mm bajas, pon su corrección vertical en −2.

Las correcciones valen para todo lo que imprime este complemento (botón Imprimir, botones de Home Assistant y automatizaciones). La vista previa sigue mostrando la etiqueta tal cual se diseñó.

## Plantillas y botones de Home Assistant

Pulsa **Guardar como plantilla** para conservar una etiqueta. Las plantillas aparecen en la pantalla y, con MQTT configurado, cada una se convierte en un **botón** en Home Assistant, en el dispositivo **Label Studio** (por ejemplo `button.label_studio_print_abierto`). Al pulsarlo imprime la plantilla con las fechas y plantillas rellenadas en ese momento. Un sensor **Última impresión** en el mismo dispositivo muestra el resultado de lo último que se imprimió desde Home Assistant.

MQTT se configura solo si tienes el complemento **Mosquitto broker**. Para otro broker, rellena las opciones MQTT en la pestaña **Configuración** (más abajo). La tarjeta **Plantillas** de la pantalla indica si la conexión funciona.

Para un botón en el panel, añade una tarjeta **Botón** con la entidad del botón de la plantilla. En automatizaciones y scripts, usa la acción `button.press`.

### Imprimir desde automatizaciones

Las automatizaciones y scripts también pueden imprimir cualquier etiqueta, con o sin plantilla, publicando un JSON en el tema MQTT `dymo_labels/print`:

```yaml
action: mqtt.publish
data:
  topic: dymo_labels/print
  payload: '{"template": "Abierto", "copies": 2}'
```

Con `template` imprime esa plantilla; cualquier otro campo sobreescribe sus ajustes. Sin `template`, el JSON describe una etiqueta completa:

```json
{
  "text": "Leche\nAbierto {{ now().strftime('%d-%m') }}",
  "label_size": "11354",
  "graphic": "icon",
  "icon": "mdi:fridge",
  "image_position": "left",
  "copies": 1
}
```

| Campo | Valores |
|---|---|
| `text` | El texto; una línea por `\n`. Admite plantillas de Home Assistant. |
| `label_size` | Un número de etiqueta DYMO, p. ej. `11354` (57 × 32 mm) o `99010` (89 × 28 mm). |
| `graphic` | `icon`, `qr` o vacío para sin imagen. Si falta, se usa icono si lo hay, si no un QR. |
| `icon` | `mdi:nombre` o un emoji. |
| `qr` | Contenido del QR. Admite plantillas. |
| `image_position` | `left`, `right`, `top` o `bottom`. |
| `icon_size` | Tamaño de la imagen, 20–100 (% del mayor que cabe). |
| `font` | `roboto`, `roboto-condensed`, `dejavu-sans`, `dejavu-serif` o `dejavu-mono`. |
| `weight` | `bold` o `regular`. |
| `align` | `left`, `center` o `right`. |
| `text_size` | Tamaño en puntos; `0` o ausente para automático. |
| `language` | División de palabras: `es`, `nl_NL`, `en_US`, `de_DE` o `fr`. |
| `date` | `today` (al imprimir), una fecha como `2026-09-29` o texto libre. |
| `date_format` | `%d-%m-%Y`, `%d/%m/%Y`, `%Y-%m-%d`, `%d %b %Y` o `%a %d %b`. |
| `icon_margin`, `text_margin`, `gap` | Espaciado en mm. |
| `copies` | Número de etiquetas. |

### El diseño «etiquetado» (tagged)

Para etiquetas de inventario y similares, `"layout": "tagged"` imprime un diseño fijo: una pestaña arriba a la izquierda, un título grande, una línea debajo, un código en una caja abajo a la izquierda y un QR abajo a la derecha. Puede ir en blanco sobre negro.

```json
{
  "layout": "tagged",
  "tag": "ITEM",
  "tag_style": "outline",
  "title": "Taladro sin cable",
  "subtitle": "Sótano › Estante B",
  "code": "I-0142",
  "qr": "I-0142",
  "invert": false,
  "label_size": "11354"
}
```

| Campo | Valores |
|---|---|
| `tag` | Una palabra corta en mayúsculas, como `UBICACIÓN` o `ITEM`. Opcional. |
| `tag_style` | `filled` (píldora sólida) u `outline`. |
| `title` | El texto principal, tan grande como quepa en dos líneas como mucho. Un título como `Caja 2 · Camping` se parte tras el punto. |
| `subtitle` | Una línea más pequeña bajo el título; se acorta con … si no cabe. |
| `code` | Un código corto, impreso en una caja. |
| `qr` | Contenido del QR. |
| `invert` | `true` imprime blanco sobre negro; el QR conserva fondo blanco para que siga leyéndose. |

El título usa Bricolage Grotesque; la pestaña y el subtítulo, Figtree (ambas incluidas, licencia SIL Open Font); el código, DejaVu Sans Mono. El resto de campos del diseño normal se ignoran.

## Compartir la DYMO USB en la red

Si tu DYMO está por **USB**, Label Studio puede compartirla en la red para que ordenadores y móviles impriman en ella como en cualquier impresora. Activa **Compartir esta impresora en la red** en **Ajustes de impresora**. Está apagado por defecto y solo aparece con la conexión **USB directa**.

Se anuncia por **Bonjour/AirPrint** como **DYMO LabelWriter**, así que macOS, iOS, Windows y Linux la encuentran al añadir una impresora. Para añadirla a mano, usa la dirección que aparece en los ajustes, del tipo `ipp://192.168.1.10:631/printers/DYMO`. Los equipos pueden elegir entre tus tamaños favoritos.

Para anunciarse, el complemento usa la red del anfitrión. Su interfaz web solo responde a lo que llega por Home Assistant, así que no se puede abrir desde otros equipos. Home Assistant le asigna un puerto libre.

Si el puerto **631** ya está ocupado, por ejemplo por otro servidor CUPS, cambia **Puerto de la impresora compartida** en la pestaña **Configuración** y reinicia el complemento. Los equipos que añadieron la impresora a mano necesitan la dirección nueva.

## Configuración

Casi todo se ajusta en la pantalla, en **Ajustes de impresora**. La pestaña **Configuración** del complemento tiene:

| Opción | Descripción |
|---|---|
| **Conexión de la impresora** (`backend`) | `direct`: al USB de abajo. `network`: por la red a un print server DYMO. `cups`: a través de una cola CUPS. |
| **Dispositivo USB** (`device`) | El dispositivo de la impresora, normalmente `/dev/usb/lp0`. Solo con la conexión directa. |
| **Dirección de la impresora de red** (`printer_host`) | IP de la DYMO en la red, p. ej. `192.168.1.50`. Solo con la conexión por red. |
| **Puerto de la impresora de red** (`printer_port`) | Puerto raw, **9100** para un DYMO LabelWriter Print Server. |
| **Nombre de impresora CUPS** (`cups_printer`) | Con la conexión `cups` o el repuesto por CUPS. |
| **Recurrir a CUPS** (`fallback_cups`) | Prueba CUPS si falla la impresión por USB directa. |
| **Puerto de la impresora compartida** (`share_port`) | Puerto en el que imprimen los demás equipos al compartir la DYMO USB. Por defecto, **631**. Reinicia después de cambiarlo. |
| **Broker MQTT, puerto, usuario, contraseña** | Tu broker MQTT, para los botones. Deja el broker vacío para usar el complemento Mosquitto. |

## Problemas

- **«USB printer device does not exist»:** comprueba que la impresora está encendida y conectada y reinicia el complemento. Suele ser `/dev/usb/lp0`; una segunda impresora USB puede ser `/dev/usb/lp1`.
- **«Could not reach the network printer…»:** revisa la IP y el puerto (9100), que el print server esté encendido y en la misma red, y que no lo tape un cortafuegos o una VLAN. Una IP fija evita que cambie.
- **Las etiquetas salen altas, bajas o descentradas:** pon una corrección de impresión para ese tamaño (ver arriba).
- **No hay botones en Home Assistant:** mira la tarjeta **Plantillas**. Si dice que no hay conexión con MQTT, revisa las opciones MQTT y el registro del complemento.
- **«port 631 cannot be used»:** otro programa usa ese puerto. Cambia **Puerto de la impresora compartida** en **Configuración** y reinicia.
- **Los equipos no encuentran la impresora compartida:** mira el estado en **Ajustes de impresora → Impresora de red**. Bonjour solo funciona dentro de una red (VLAN); si no, añádela por su dirección.

## Soporte

Cuenta los problemas e ideas en [GitHub](https://github.com/DIAZGZA/ha-label-studio-dymo/issues).
