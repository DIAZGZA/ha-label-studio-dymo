# Label Studio

<a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.md">🇪🇸 Español</a> · <b>🇬🇧 English</b> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.fr.md">🇫🇷 Français</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.it.md">🇮🇹 Italiano</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.de.md">🇩🇪 Deutsch</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.pt.md">🇵🇹 Português</a>

Design and print labels on a **DYMO LabelWriter** from Home Assistant, connected by **USB** or on the **network** (for example with a *DYMO LabelWriter Print Server*).

## Requirements

- Home Assistant **OS** or **Supervised** (Container and Core installations have no add-ons).
- A DYMO **LabelWriter 400 or 450 series**. The 4XL and the 550 series use another print head or protocol and are not supported.
- A **USB** connection, or a **network** one through a print server on port 9100 (raw/AppSocket).
- For print buttons in Home Assistant: an **MQTT broker** and the MQTT integration. The **Mosquitto broker** add-on is used automatically.

## First steps

1. Connect the LabelWriter (by USB or to your print server) and start this add-on.
2. Open **Label Studio** in the sidebar.
3. Press the **gear** at the top right. Choose the **Connection** (see below), tick the label sizes you use, pick the default one and save.
4. Type a text, check the preview and press **Print**.

The page follows your Home Assistant theme, dark mode included. It is in Spanish when Home Assistant is, and in English otherwise.

## 🖨️ Connecting the printer

Under **Printer settings → Connection**:

| Connection | When to use it |
|---|---|
| **Direct USB** | The DYMO is plugged into your Home Assistant by USB. The usual case. |
| **Network (print server)** | The DYMO is on the network behind a print server, a box or a router with a USB port. |
| **CUPS** | You print through a CUPS queue that is already set up. |

### Network printer (DYMO LabelWriter Print Server)

Labels are sent over **raw TCP to port 9100** (AppSocket/JetDirect), which is how that device prints.

1. Find the **IP** of the print server. A **static** one is best, so it does not change.
2. Under **Connection** choose **Network (print server)**.
3. Enter the **IP address** and leave the **port** at **9100**.
4. Save and print a test label.

> A network printer is already shared by its own server, so “Share this printer on the network” is only available with **Direct USB**.

## Designing a label

- **Text:** one line per row. Long lines wrap and the text grows to fill the label. Words that are too long are split at syllables; choose the **Hyphenation** language of your text.
- **Font, weight and alignment:** Roboto, Roboto Condensed (fits more text), DejaVu Sans, DejaVu Serif or DejaVu Sans Mono; bold or regular; left, centre or right.
- **Text size:** *Auto* makes it as large as fits. A size in points is only reduced when it does not fit.
- **Image:** *None*, *Icon* or *QR code*, one per label at most.
  - Icons: search all [Material Design Icons](https://pictogrammers.com/library/mdi/), type `mdi:name` or paste an emoji.
  - QR codes: any text or URL.
  - **Position** places the image left, right, above or below the text; **Size** scales it.
- **Date:** none, *Today, when printed* or a fixed date, in the format you choose.
- **Advanced:** margins of the icon and the text, and the space between them, in mm.

### Home Assistant templates

The text and QR codes accept [Home Assistant templates](https://www.home-assistant.io/docs/configuration/templating/). They are filled in when printing, also from a button or an automation, and the preview shows the result:

| Template | Prints |
|---|---|
| `{{ now().strftime('%d-%m-%Y') }}` | today's date |
| `{{ now().strftime('%H:%M') }}` | the current time |
| `{{ (now() + timedelta(days=3)).strftime('%d-%m') }}` | the date 3 days from now |
| `{{ states('sensor.freezer_temperature') }}` | the state of an entity |

Press **Use Home Assistant templates** below the text field to see these examples.

## Sizes, favourites and print correction

All 55 sizes of DYMO's LabelWriter 400/450 driver are included. Under **Printer settings → Label sizes**:

- **Tick your favourites.** Only these appear on the label screen and are offered to other computers when you share the printer.
- **Default label:** the one selected at start and when printing over the network.
- **Print correction:** if a size prints off-centre, correct it in mm. Horizontal **+** moves the print right; vertical **−** moves it up. If 11354 labels print 2 mm too low, set their vertical correction to −2.

Corrections apply to everything this add-on prints. The preview keeps showing the label as designed.

## Templates and Home Assistant buttons

Press **Save as template** to keep a label. With MQTT, every template becomes a **button** in Home Assistant, in the **Label Studio** device. Pressing it prints the template with the dates and templates of that moment. The **Last print** sensor shows the result of the last print made from Home Assistant.

MQTT sets itself up if you have the **Mosquitto broker** add-on. For another broker, fill in the MQTT options in the **Configuration** tab. The **Templates** card tells you whether the connection works.

For a dashboard button, add a **Button** card with the template's button entity. In automations and scripts, use `button.press`.

### Printing from automations

Automations and scripts can print any label by publishing JSON to the MQTT topic `dymo_labels/print`:

```yaml
action: mqtt.publish
data:
  topic: dymo_labels/print
  payload: '{"template": "Opened", "copies": 2}'
```

`template` prints that template; any other field overrides its settings. Without `template`, the JSON describes a whole label:

```json
{
  "text": "Milk\nOpened {{ now().strftime('%d-%m') }}",
  "label_size": "11354",
  "graphic": "icon",
  "icon": "mdi:fridge",
  "image_position": "left",
  "copies": 1
}
```

| Field | Values |
|---|---|
| `text` | The text; one line per `\n`. Home Assistant templates work. |
| `label_size` | A DYMO label number, e.g. `11354` (57 × 32 mm) or `99010` (89 × 28 mm). |
| `graphic` | `icon`, `qr` or empty for no image. If missing, the icon is used if there is one, otherwise a QR code. |
| `icon` | `mdi:name` or an emoji. |
| `qr` | QR code content. Templates work. |
| `image_position` | `left`, `right`, `top` or `bottom`. |
| `icon_size` | Image size, 20–100 (% of the largest that fits). |
| `font` | `roboto`, `roboto-condensed`, `dejavu-sans`, `dejavu-serif` or `dejavu-mono`. |
| `weight` | `bold` or `regular`. |
| `align` | `left`, `center` or `right`. |
| `text_size` | Size in points; `0` or missing for automatic. |
| `language` | Hyphenation: `es`, `nl_NL`, `en_US`, `de_DE` or `fr`. |
| `date` | `today` (when printed), a date such as `2026-09-29` or free text. |
| `date_format` | `%d-%m-%Y`, `%d/%m/%Y`, `%Y-%m-%d`, `%d %b %Y` or `%a %d %b`. |
| `icon_margin`, `text_margin`, `gap` | Spacing in mm. |
| `copies` | Number of labels. |

### The “tagged” layout

For inventory labels, `"layout": "tagged"` prints a fixed design: a tag at the top left, a large title, a line below it, a code in a box at the bottom left and a QR code at the bottom right. It can be white on black.

```json
{
  "layout": "tagged",
  "tag": "ITEM",
  "tag_style": "outline",
  "title": "Cordless drill",
  "subtitle": "Basement › Shelf B",
  "code": "I-0142",
  "qr": "I-0142",
  "invert": false,
  "label_size": "11354"
}
```

| Field | Values |
|---|---|
| `tag` | A short word in capitals. Optional. |
| `tag_style` | `filled` (solid) or `outline`. |
| `title` | The main text, as large as fits on two lines at most. A title with `·` breaks after the dot. |
| `subtitle` | A smaller line below the title; shortened with … if it does not fit. |
| `code` | A short code, printed in a box. |
| `qr` | QR code content. |
| `invert` | `true` prints white on black; the QR code keeps its white background so it stays readable. |

The title uses Bricolage Grotesque; the tag and subtitle, Figtree (both included, SIL Open Font licence); the code, DejaVu Sans Mono. The other fields of the normal layout are ignored.

## Sharing the USB DYMO on the network

With the **Direct USB** connection, computers and phones can print to your DYMO like any other printer. Turn on **Share this printer on the network** in **Printer settings**. It is off by default.

It is announced over **Bonjour/AirPrint** as **DYMO LabelWriter**, so macOS, iOS, Windows and Linux find it. To add it by hand, use the address shown in the settings, such as `ipp://192.168.1.10:631/printers/DYMO`. Computers can choose among your favourite sizes.

The add-on uses the host network for this. Its web page only answers through Home Assistant, which assigns it a free port, so other computers cannot open it.

If port **631** is already in use, for example by another CUPS server, change **Shared printer port** in the **Configuration** tab and restart the add-on. Computers where you added the printer by hand need the new address.

## Configuration

Almost everything is under **Printer settings** on the page. The add-on's **Configuration** tab has:

| Option | Description |
|---|---|
| **Printer connection** (`backend`) | `direct`: the USB device below. `network`: a DYMO print server. `cups`: a CUPS queue. |
| **USB device** (`device`) | Usually `/dev/usb/lp0`. Only with the direct connection. |
| **Network printer address** (`printer_host`) | IP of the DYMO, e.g. `192.168.1.50`. Only with the network connection. |
| **Network printer port** (`printer_port`) | Raw port, **9100** for a DYMO LabelWriter Print Server. |
| **CUPS printer name** (`cups_printer`) | For the `cups` connection or the CUPS fallback. |
| **Fall back to CUPS** (`fallback_cups`) | Tries CUPS when direct USB printing fails. |
| **Shared printer port** (`share_port`) | Port other computers print to when you share the USB DYMO. **631** by default. Restart after changing it. |
| **MQTT broker, port, username, password** | Your broker, for the buttons. Leave it empty to use Mosquitto. |

## Troubleshooting

- **“USB printer device does not exist”:** check that the printer is on and connected, and restart the add-on. It is usually `/dev/usb/lp0`; a second USB printer may be `/dev/usb/lp1`.
- **“Could not reach the network printer…”:** check the IP and the port (9100), that the print server is on and on the same network, and that no firewall or VLAN is in the way.
- **Labels print too high, too low or off-centre:** set a print correction for that size.
- **No buttons in Home Assistant:** look at the **Templates** card. If there is no MQTT connection, check the MQTT options and the add-on log.
- **“port 631 cannot be used”:** another program uses it. Change **Shared printer port** in **Configuration** and restart.
- **Computers do not find the shared printer:** check its status in **Printer settings → Network printer**. Bonjour only works within one network (VLAN); otherwise add the printer by its address.

## Support

Report problems and ideas on [GitHub](https://github.com/DIAZGZA/ha-label-studio-dymo/issues).
