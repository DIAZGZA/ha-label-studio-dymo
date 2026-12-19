# Label Studio

<a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.md">🇪🇸 Español</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.en.md">🇬🇧 English</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.fr.md">🇫🇷 Français</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.it.md">🇮🇹 Italiano</a> · <b>🇩🇪 Deutsch</b> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.pt.md">🇵🇹 Português</a>

Gestalte und drucke Etiketten auf einem **DYMO LabelWriter** aus Home Assistant, per **USB** oder im **Netzwerk** (zum Beispiel mit einem *DYMO LabelWriter Print Server*).

## Voraussetzungen

- Home Assistant **OS** oder **Supervised** (bei Container und Core gibt es keine Add-ons).
- Ein DYMO **LabelWriter der Serie 400 oder 450**. Der 4XL und die Serie 550 haben einen anderen Druckkopf oder ein anderes Protokoll und werden nicht unterstützt.
- Eine **USB**-Verbindung oder eine **Netzwerk**verbindung über einen Druckserver auf Port 9100 (raw/AppSocket).
- Für Druckknöpfe in Home Assistant: ein **MQTT-Broker** und die MQTT-Integration. Das Add-on **Mosquitto broker** wird automatisch verwendet.

## Erste Schritte

1. Schließe den LabelWriter an (per USB oder am Druckserver) und starte dieses Add-on.
2. Öffne **Label Studio** in der Seitenleiste.
3. Drücke oben rechts auf das **Zahnrad**. Wähle die **Connection** (siehe unten), kreuze deine Etikettengrößen an, lege die Standardgröße fest und speichere.
4. Gib einen Text ein, sieh dir die Vorschau an und drücke **Print**.

Die Oberfläche folgt deinem Home-Assistant-Theme, auch im Dunkelmodus. Sie ist auf Spanisch, wenn Home Assistant es ist, sonst auf Englisch; deshalb nennt dieses Handbuch die englischen Namen.

## 🖨️ Den Drucker verbinden

Unter **Printer settings → Connection**:

| Verbindung | Wann |
|---|---|
| **Direct USB** | Der DYMO hängt per USB an deinem Home Assistant. Der Normalfall. |
| **Network (print server)** | Der DYMO hängt im Netzwerk hinter einem Druckserver, einer Box oder einem Router mit USB-Anschluss. |
| **CUPS** | Du druckst über eine bereits eingerichtete CUPS-Warteschlange. |

### Netzwerkdrucker (DYMO LabelWriter Print Server)

Die Etiketten gehen als **rohes TCP an Port 9100** (AppSocket/JetDirect), so druckt dieses Gerät.

1. Finde die **IP** des Druckservers heraus. Am besten eine **feste**, damit sie sich nicht ändert.
2. Wähle unter **Connection** die Option **Network (print server)**.
3. Trage die **IP-Adresse** ein und lass den **Port** auf **9100**.
4. Speichere und drucke ein Testetikett.

> Ein Netzwerkdrucker wird schon von seinem eigenen Server geteilt. „Share this printer on the network“ gibt es deshalb nur mit **Direct USB**.

## Ein Etikett gestalten

- **Text:** eine Zeile pro Reihe. Lange Zeilen werden umbrochen, und der Text wächst, bis er das Etikett füllt. Zu lange Wörter werden nach Silben getrennt; wähle die Sprache deines Textes unter **Hyphenation**.
- **Schrift, Stärke und Ausrichtung:** Roboto, Roboto Condensed (mehr Text), DejaVu Sans, DejaVu Serif oder DejaVu Sans Mono; fett oder normal; links, mittig oder rechts.
- **Textgröße:** *Auto* macht ihn so groß wie möglich. Eine Größe in Punkt wird nur verkleinert, wenn der Text nicht passt.
- **Bild:** *None*, *Icon* oder *QR code*, höchstens eines pro Etikett.
  - Symbole: Durchsuche alle [Material Design Icons](https://pictogrammers.com/library/mdi/), gib `mdi:name` ein oder füge ein Emoji ein.
  - QR-Codes: beliebiger Text oder URL.
  - **Position** setzt das Bild links, rechts, über oder unter den Text; **Size** ändert seine Größe.
- **Datum:** keines, *Today, when printed* (das heutige beim Drucken) oder ein festes, im gewünschten Format.
- **Advanced:** Ränder von Symbol und Text und der Abstand dazwischen, in mm.

### Home-Assistant-Templates

Text und QR-Codes verstehen [Home-Assistant-Templates](https://www.home-assistant.io/docs/configuration/templating/). Sie werden beim Drucken ausgefüllt, auch über einen Knopf oder eine Automation, und die Vorschau zeigt das Ergebnis:

| Template | Druckt |
|---|---|
| `{{ now().strftime('%d-%m-%Y') }}` | das heutige Datum |
| `{{ now().strftime('%H:%M') }}` | die aktuelle Uhrzeit |
| `{{ (now() + timedelta(days=3)).strftime('%d-%m') }}` | das Datum in 3 Tagen |
| `{{ states('sensor.gefrierschrank_temperatur') }}` | den Zustand einer Entität |

Drücke unter dem Textfeld auf **Use Home Assistant templates**, um diese Beispiele zu sehen.

## Größen, Favoriten und Druckkorrektur

Alle 55 Größen des DYMO-Treibers für LabelWriter 400/450 sind enthalten. Unter **Printer settings → Label sizes**:

- **Kreuze deine Favoriten an.** Nur sie erscheinen auf der Seite und werden anderen Computern angeboten, wenn du den Drucker teilst.
- **Default label:** die Größe beim Start und beim Drucken über das Netzwerk.
- **Print correction:** Druckt eine Größe versetzt, korrigiere sie in mm. Horizontal **+** verschiebt nach rechts, vertikal **−** nach oben. Druckt 11354 um 2 mm zu tief, setze die vertikale Korrektur auf −2.

Die Korrekturen gelten für alles, was dieses Add-on druckt. Die Vorschau zeigt das Etikett weiterhin wie gestaltet.

## Vorlagen und Knöpfe in Home Assistant

Drücke **Save as template**, um ein Etikett zu behalten. Mit MQTT wird jede Vorlage zu einem **Knopf** in Home Assistant, im Gerät **Label Studio**. Er druckt die Vorlage mit Datum und Werten dieses Moments. Der Sensor **Last print** zeigt das Ergebnis des letzten Drucks aus Home Assistant.

MQTT richtet sich mit dem Add-on **Mosquitto broker** selbst ein. Für einen anderen Broker fülle die MQTT-Optionen im Reiter **Konfiguration** aus. Die Karte **Templates** zeigt, ob die Verbindung steht.

Für einen Knopf im Dashboard füge eine **Schaltflächen**-Karte mit der Entität der Vorlage hinzu. In Automationen und Skripten verwendest du `button.press`.

### Aus Automationen drucken

Automationen und Skripte können jedes Etikett drucken, indem sie JSON an das MQTT-Topic `dymo_labels/print` senden:

```yaml
action: mqtt.publish
data:
  topic: dymo_labels/print
  payload: '{"template": "Geöffnet", "copies": 2}'
```

`template` druckt diese Vorlage; jedes weitere Feld überschreibt ihre Einstellungen. Ohne `template` beschreibt das JSON ein ganzes Etikett:

```json
{
  "text": "Milch\nGeöffnet {{ now().strftime('%d-%m') }}",
  "label_size": "11354",
  "graphic": "icon",
  "icon": "mdi:fridge",
  "image_position": "left",
  "copies": 1
}
```

| Feld | Werte |
|---|---|
| `text` | Der Text; eine Zeile pro `\n`. Templates sind möglich. |
| `label_size` | Eine DYMO-Etikettennummer, z. B. `11354` (57 × 32 mm) oder `99010` (89 × 28 mm). |
| `graphic` | `icon`, `qr` oder leer für kein Bild. Fehlt es, gilt das Symbol, falls vorhanden, sonst ein QR-Code. |
| `icon` | `mdi:name` oder ein Emoji. |
| `qr` | Inhalt des QR-Codes. Templates sind möglich. |
| `image_position` | `left`, `right`, `top` oder `bottom`. |
| `icon_size` | Bildgröße, 20–100 (% der größtmöglichen). |
| `font` | `roboto`, `roboto-condensed`, `dejavu-sans`, `dejavu-serif` oder `dejavu-mono`. |
| `weight` | `bold` oder `regular`. |
| `align` | `left`, `center` oder `right`. |
| `text_size` | Größe in Punkt; `0` oder weggelassen für automatisch. |
| `language` | Silbentrennung: `es`, `nl_NL`, `en_US`, `de_DE` oder `fr`. |
| `date` | `today` (beim Drucken), ein Datum wie `2026-09-29` oder freier Text. |
| `date_format` | `%d-%m-%Y`, `%d/%m/%Y`, `%Y-%m-%d`, `%d %b %Y` oder `%a %d %b`. |
| `icon_margin`, `text_margin`, `gap` | Abstände in mm. |
| `copies` | Anzahl der Etiketten. |

### Das Layout „tagged“

Für Inventaretiketten druckt `"layout": "tagged"` eine feste Gestaltung: oben links eine Marke, ein großer Titel, darunter eine Zeile, unten links ein Code im Kasten und unten rechts ein QR-Code. Auch Weiß auf Schwarz ist möglich.

```json
{
  "layout": "tagged",
  "tag": "ITEM",
  "tag_style": "outline",
  "title": "Akkuschrauber",
  "subtitle": "Keller › Regal B",
  "code": "I-0142",
  "qr": "I-0142",
  "invert": false,
  "label_size": "11354"
}
```

| Feld | Werte |
|---|---|
| `tag` | Ein kurzes Wort in Großbuchstaben. Optional. |
| `tag_style` | `filled` (gefüllt) oder `outline` (Umriss). |
| `title` | Der Haupttext, so groß wie möglich auf höchstens zwei Zeilen. Ein Titel mit `·` wird nach dem Punkt umbrochen. |
| `subtitle` | Eine kleinere Zeile unter dem Titel; wird bei Platzmangel mit … gekürzt. |
| `code` | Ein kurzer Code in einem Kasten. |
| `qr` | Inhalt des QR-Codes. |
| `invert` | `true` druckt Weiß auf Schwarz; der QR-Code behält seinen weißen Grund und bleibt lesbar. |

Der Titel verwendet Bricolage Grotesque, Marke und Untertitel Figtree (beide enthalten, SIL-Open-Font-Lizenz), der Code DejaVu Sans Mono. Die übrigen Felder des normalen Layouts werden ignoriert.

## Den USB-DYMO im Netzwerk teilen

Mit **Direct USB** können Computer und Handys auf deinem DYMO wie auf jedem anderen Drucker drucken. Schalte in **Printer settings** die Option **Share this printer on the network** ein. Standardmäßig ist sie aus.

Er meldet sich über **Bonjour/AirPrint** als **DYMO LabelWriter**, sodass macOS, iOS, Windows und Linux ihn finden. Zum Hinzufügen von Hand nimm die Adresse aus den Einstellungen, etwa `ipp://192.168.1.10:631/printers/DYMO`. Computer können unter deinen Favoriten wählen.

Das Add-on nutzt dafür das Netzwerk des Hosts. Seine Webseite antwortet nur über Home Assistant, das ihr einen freien Port zuweist; andere Computer können sie nicht öffnen.

Ist Port **631** schon belegt, zum Beispiel durch einen anderen CUPS-Server, ändere **Shared printer port** im Reiter **Konfiguration** und starte das Add-on neu. Computer, auf denen du den Drucker von Hand hinzugefügt hast, brauchen die neue Adresse.

## Konfiguration

Fast alles stellst du auf der Seite unter **Printer settings** ein. Der Reiter **Konfiguration** des Add-ons enthält:

| Option | Beschreibung |
|---|---|
| **Printer connection** (`backend`) | `direct`: das USB-Gerät unten. `network`: ein DYMO-Druckserver. `cups`: eine CUPS-Warteschlange. |
| **USB device** (`device`) | Meist `/dev/usb/lp0`. Nur bei direkter Verbindung. |
| **Network printer address** (`printer_host`) | IP des DYMO, z. B. `192.168.1.50`. Nur bei Netzwerkverbindung. |
| **Network printer port** (`printer_port`) | Raw-Port, **9100** beim DYMO LabelWriter Print Server. |
| **CUPS printer name** (`cups_printer`) | Für die Verbindung `cups` oder den Rückgriff auf CUPS. |
| **Fall back to CUPS** (`fallback_cups`) | Versucht CUPS, wenn der USB-Druck fehlschlägt. |
| **Shared printer port** (`share_port`) | Port, an den andere Computer drucken, wenn du den USB-DYMO teilst. Standard **631**. Nach einer Änderung neu starten. |
| **MQTT broker, port, username, password** | Dein Broker für die Knöpfe. Leer lassen, um Mosquitto zu verwenden. |

## Probleme

- **„USB printer device does not exist“:** Prüfe, ob der Drucker eingeschaltet und verbunden ist, und starte das Add-on neu. Meist ist es `/dev/usb/lp0`; ein zweiter USB-Drucker kann `/dev/usb/lp1` sein.
- **„Could not reach the network printer…“:** Prüfe IP und Port (9100), ob der Druckserver läuft und im selben Netzwerk ist und ob eine Firewall oder ein VLAN stört.
- **Etiketten zu hoch, zu tief oder versetzt:** Stelle für diese Größe eine Druckkorrektur ein.
- **Keine Knöpfe in Home Assistant:** Sieh auf die Karte **Templates**. Fehlt die MQTT-Verbindung, prüfe die MQTT-Optionen und das Protokoll des Add-ons.
- **„port 631 cannot be used“:** Ein anderes Programm nutzt ihn. Ändere **Shared printer port** unter **Konfiguration** und starte neu.
- **Computer finden den geteilten Drucker nicht:** Sieh den Status unter **Printer settings → Network printer** nach. Bonjour funktioniert nur innerhalb eines Netzwerks (VLAN); füge ihn sonst über seine Adresse hinzu.

## Unterstützung

Melde Probleme und Ideen auf [GitHub](https://github.com/DIAZGZA/ha-label-studio-dymo/issues).
