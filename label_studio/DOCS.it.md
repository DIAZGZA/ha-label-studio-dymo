# Label Studio

<a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.md">🇪🇸 Español</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.en.md">🇬🇧 English</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.fr.md">🇫🇷 Français</a> · <b>🇮🇹 Italiano</b> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.de.md">🇩🇪 Deutsch</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.pt.md">🇵🇹 Português</a>

Crea e stampa etichette su una **DYMO LabelWriter** da Home Assistant, via **USB** o in **rete** (ad esempio con un *DYMO LabelWriter Print Server*).

## Requisiti

- Home Assistant **OS** o **Supervised** (le installazioni Container e Core non hanno componenti aggiuntivi).
- Una DYMO **LabelWriter serie 400 o 450**. La 4XL e la serie 550 usano un'altra testina o un altro protocollo e non sono compatibili.
- Un collegamento **USB**, oppure di **rete** tramite un server di stampa sulla porta 9100 (raw/AppSocket).
- Per i pulsanti di stampa in Home Assistant: un **broker MQTT** e l'integrazione MQTT. Il componente **Mosquitto broker** viene usato automaticamente.

## Primi passi

1. Collega la LabelWriter (via USB o al tuo server di stampa) e avvia questo componente.
2. Apri **Label Studio** nella barra laterale.
3. Premi l'**ingranaggio** in alto a destra. Scegli la **Connection** (vedi sotto), spunta i formati che usi, scegli quello predefinito e salva.
4. Scrivi un testo, guarda l'anteprima e premi **Print**.

La schermata segue il tema di Home Assistant, modalità scura inclusa. È in spagnolo se lo è Home Assistant, altrimenti in inglese: per questo il manuale cita i nomi inglesi.

## 🖨️ Collegare la stampante

In **Printer settings → Connection**:

| Collegamento | Quando usarlo |
|---|---|
| **Direct USB** | La DYMO è collegata via USB al tuo Home Assistant. È il caso normale. |
| **Network (print server)** | La DYMO è in rete dietro un server di stampa, un adattatore o un router con porta USB. |
| **CUPS** | Stampi tramite una coda CUPS già configurata. |

### Stampante di rete (DYMO LabelWriter Print Server)

Le etichette vengono inviate in **TCP grezzo alla porta 9100** (AppSocket/JetDirect), il modo in cui stampa quel dispositivo.

1. Trova l'**IP** del server di stampa. Meglio se **fisso**, così non cambia.
2. In **Connection** scegli **Network (print server)**.
3. Inserisci l'**indirizzo IP** e lascia la **porta** a **9100**.
4. Salva e stampa un'etichetta di prova.

> Una stampante di rete è già condivisa dal suo server, quindi «Share this printer on the network» è disponibile solo con **Direct USB**.

## Creare un'etichetta

- **Testo:** una riga per linea. Le righe lunghe vanno a capo e il testo cresce fino a riempire l'etichetta. Le parole troppo lunghe si dividono in sillabe; scegli la lingua del testo in **Hyphenation**.
- **Carattere, peso e allineamento:** Roboto, Roboto Condensed (più testo), DejaVu Sans, DejaVu Serif o DejaVu Sans Mono; grassetto o normale; a sinistra, al centro o a destra.
- **Dimensione del testo:** *Auto* lo rende grande quanto possibile. Una dimensione in punti si riduce solo se il testo non ci sta.
- **Immagine:** *None*, *Icon* o *QR code*, al massimo una per etichetta.
  - Icone: cerca tra tutte le [Material Design Icons](https://pictogrammers.com/library/mdi/), scrivi `mdi:nome` o incolla un'emoji.
  - Codici QR: qualsiasi testo o URL.
  - **Position** mette l'immagine a sinistra, a destra, sopra o sotto il testo; **Size** ne regola la dimensione.
- **Data:** nessuna, *Today, when printed* (quella di oggi, alla stampa) o una data fissa, nel formato che preferisci.
- **Advanced:** margini dell'icona e del testo, e spazio tra i due, in mm.

### Template di Home Assistant

Il testo e i QR accettano i [template di Home Assistant](https://www.home-assistant.io/docs/configuration/templating/). Si compilano alla stampa, anche da un pulsante o un'automazione, e l'anteprima mostra il risultato:

| Template | Stampa |
|---|---|
| `{{ now().strftime('%d-%m-%Y') }}` | la data di oggi |
| `{{ now().strftime('%H:%M') }}` | l'ora attuale |
| `{{ (now() + timedelta(days=3)).strftime('%d-%m') }}` | la data tra 3 giorni |
| `{{ states('sensor.temperatura_congelatore') }}` | lo stato di un'entità |

Premi **Use Home Assistant templates** sotto il campo di testo per vedere questi esempi.

## Formati, preferiti e correzione di stampa

Ci sono tutti i 55 formati del driver DYMO LabelWriter 400/450. In **Printer settings → Label sizes**:

- **Spunta i preferiti.** Solo questi compaiono nella schermata e vengono offerti agli altri computer quando condividi la stampante.
- **Default label:** quella scelta all'avvio e per la stampa in rete.
- **Print correction:** se un formato esce decentrato, correggilo in mm. Orizzontale **+** sposta a destra; verticale **−** in alto. Se le 11354 escono 2 mm troppo in basso, imposta la correzione verticale a −2.

Le correzioni valgono per tutto ciò che stampa questo componente. L'anteprima mostra sempre l'etichetta come è stata disegnata.

## Modelli e pulsanti di Home Assistant

Premi **Save as template** per conservare un'etichetta. Con MQTT ogni modello diventa un **pulsante** in Home Assistant, nel dispositivo **Label Studio**. Premendolo si stampa il modello con date e valori di quel momento. Il sensore **Last print** mostra il risultato dell'ultima stampa avviata da Home Assistant.

MQTT si configura da solo con il componente **Mosquitto broker**. Per un altro broker, compila le opzioni MQTT nella scheda **Configurazione**. Il riquadro **Templates** indica se la connessione funziona.

Per un pulsante nella dashboard, aggiungi una scheda **Pulsante** con l'entità del modello. In automazioni e script usa `button.press`.

### Stampare dalle automazioni

Automazioni e script possono stampare qualsiasi etichetta pubblicando un JSON nell'argomento MQTT `dymo_labels/print`:

```yaml
action: mqtt.publish
data:
  topic: dymo_labels/print
  payload: '{"template": "Aperto", "copies": 2}'
```

`template` stampa quel modello; ogni altro campo ne sostituisce le impostazioni. Senza `template`, il JSON descrive un'etichetta completa:

```json
{
  "text": "Latte\nAperto {{ now().strftime('%d-%m') }}",
  "label_size": "11354",
  "graphic": "icon",
  "icon": "mdi:fridge",
  "image_position": "left",
  "copies": 1
}
```

| Campo | Valori |
|---|---|
| `text` | Il testo; una riga per `\n`. Accetta i template. |
| `label_size` | Un numero di etichetta DYMO, ad es. `11354` (57 × 32 mm) o `99010` (89 × 28 mm). |
| `graphic` | `icon`, `qr` o vuoto per nessuna immagine. Se manca, si usa l'icona se c'è, altrimenti un QR. |
| `icon` | `mdi:nome` o un'emoji. |
| `qr` | Contenuto del QR. Accetta i template. |
| `image_position` | `left`, `right`, `top` o `bottom`. |
| `icon_size` | Dimensione dell'immagine, 20–100 (% della massima possibile). |
| `font` | `roboto`, `roboto-condensed`, `dejavu-sans`, `dejavu-serif` o `dejavu-mono`. |
| `weight` | `bold` o `regular`. |
| `align` | `left`, `center` o `right`. |
| `text_size` | Dimensione in punti; `0` o assente per automatica. |
| `language` | Divisione delle parole: `es`, `nl_NL`, `en_US`, `de_DE` o `fr`. |
| `date` | `today` (alla stampa), una data come `2026-09-29` o testo libero. |
| `date_format` | `%d-%m-%Y`, `%d/%m/%Y`, `%Y-%m-%d`, `%d %b %Y` o `%a %d %b`. |
| `icon_margin`, `text_margin`, `gap` | Spaziature in mm. |
| `copies` | Numero di etichette. |

### Il layout «tagged»

Per l'inventario, `"layout": "tagged"` stampa un disegno fisso: una linguetta in alto a sinistra, un titolo grande, una riga sotto, un codice in un riquadro in basso a sinistra e un QR in basso a destra. Può essere bianco su nero.

```json
{
  "layout": "tagged",
  "tag": "ITEM",
  "tag_style": "outline",
  "title": "Trapano a batteria",
  "subtitle": "Cantina › Scaffale B",
  "code": "I-0142",
  "qr": "I-0142",
  "invert": false,
  "label_size": "11354"
}
```

| Campo | Valori |
|---|---|
| `tag` | Una parola breve in maiuscolo. Facoltativo. |
| `tag_style` | `filled` (pieno) o `outline` (contorno). |
| `title` | Il testo principale, grande quanto possibile su due righe al massimo. Un titolo con `·` va a capo dopo il punto. |
| `subtitle` | Una riga più piccola sotto il titolo; si accorcia con … se non ci sta. |
| `code` | Un codice breve, stampato in un riquadro. |
| `qr` | Contenuto del QR. |
| `invert` | `true` stampa bianco su nero; il QR mantiene lo sfondo bianco per restare leggibile. |

Il titolo usa Bricolage Grotesque; linguetta e sottotitolo, Figtree (incluse, licenza SIL Open Font); il codice, DejaVu Sans Mono. Gli altri campi del layout normale vengono ignorati.

## Condividere la DYMO USB in rete

Con il collegamento **Direct USB**, computer e telefoni possono stampare sulla tua DYMO come su qualsiasi stampante. Attiva **Share this printer on the network** in **Printer settings**. È disattivato per impostazione predefinita.

Si annuncia via **Bonjour/AirPrint** come **DYMO LabelWriter**, quindi macOS, iOS, Windows e Linux la trovano. Per aggiungerla a mano usa l'indirizzo mostrato nelle impostazioni, del tipo `ipp://192.168.1.10:631/printers/DYMO`. I computer scelgono tra i tuoi formati preferiti.

Il componente usa per questo la rete dell'host. La sua pagina web risponde solo attraverso Home Assistant, che le assegna una porta libera: gli altri computer non possono aprirla.

Se la porta **631** è già occupata, ad esempio da un altro server CUPS, cambia **Shared printer port** nella scheda **Configurazione** e riavvia il componente. I computer in cui hai aggiunto la stampante a mano hanno bisogno del nuovo indirizzo.

## Configurazione

Quasi tutto si regola nella schermata, in **Printer settings**. La scheda **Configurazione** del componente contiene:

| Opzione | Descrizione |
|---|---|
| **Printer connection** (`backend`) | `direct`: il dispositivo USB qui sotto. `network`: un server di stampa DYMO. `cups`: una coda CUPS. |
| **USB device** (`device`) | Di solito `/dev/usb/lp0`. Solo con il collegamento diretto. |
| **Network printer address** (`printer_host`) | IP della DYMO, ad es. `192.168.1.50`. Solo con il collegamento di rete. |
| **Network printer port** (`printer_port`) | Porta raw, **9100** per un DYMO LabelWriter Print Server. |
| **CUPS printer name** (`cups_printer`) | Per il collegamento `cups` o il ripiego su CUPS. |
| **Fall back to CUPS** (`fallback_cups`) | Prova CUPS se la stampa USB fallisce. |
| **Shared printer port** (`share_port`) | Porta su cui stampano gli altri computer quando condividi la DYMO USB. Predefinita **631**. Riavvia dopo averla cambiata. |
| **MQTT broker, port, username, password** | Il tuo broker, per i pulsanti. Lascia vuoto per usare Mosquitto. |

## Problemi

- **«USB printer device does not exist»:** controlla che la stampante sia accesa e collegata e riavvia il componente. Di solito è `/dev/usb/lp0`; una seconda stampante USB può essere `/dev/usb/lp1`.
- **«Could not reach the network printer…»:** controlla IP e porta (9100), che il server sia acceso e nella stessa rete, e che nessun firewall o VLAN lo blocchi.
- **Etichette troppo in alto, in basso o decentrate:** imposta una correzione per quel formato.
- **Nessun pulsante in Home Assistant:** guarda il riquadro **Templates**. Se manca la connessione MQTT, controlla le opzioni MQTT e il registro del componente.
- **«port 631 cannot be used»:** la usa un altro programma. Cambia **Shared printer port** in **Configurazione** e riavvia.
- **I computer non trovano la stampante condivisa:** guarda lo stato in **Printer settings → Network printer**. Bonjour funziona solo nella stessa rete (VLAN); altrimenti aggiungila con il suo indirizzo.

## Assistenza

Segnala problemi e idee su [GitHub](https://github.com/DIAZGZA/ha-label-studio-dymo/issues).
