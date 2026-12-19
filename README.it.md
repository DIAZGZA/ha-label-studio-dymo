<p align="center">
  <img src="images/logo.png" alt="Label Studio for Home Assistant" width="560">
</p>

<p align="center">
  <b>Crea e stampa etichette su una DYMO LabelWriter, da Home Assistant.</b><br>
  Via USB o <b>in rete</b>, con un <i>DYMO LabelWriter Print Server</i>.
</p>

<p align="center">
  <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/releases"><img src="https://img.shields.io/github/v/release/DIAZGZA/ha-label-studio-dymo?label=version&logo=homeassistant&logoColor=white&color=0b7fdc" alt="version"></a>
  <img src="https://img.shields.io/badge/arch-aarch64%20%7C%20amd64-555" alt="architectures">
  <img src="https://img.shields.io/badge/license-MIT-informational" alt="license">
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha-label-studio-dymo"><img src="https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg" alt="Aggiungi il repository al mio Home Assistant"></a>
</p>

<p align="center"><a href="README.md">🇪🇸 Español</a> · <a href="README.en.md">🇬🇧 English</a> · <a href="README.fr.md">🇫🇷 Français</a> · <b>🇮🇹 Italiano</b> · <a href="README.de.md">🇩🇪 Deutsch</a> · <a href="README.pt.md">🇵🇹 Português</a></p>

---

Label Studio è un componente aggiuntivo di Home Assistant per le stampanti **DYMO LabelWriter**. Crea etichette con **anteprima dal vivo**, salvale come modelli e stampale da un pulsante della dashboard, un'automazione o un interruttore accanto al frigorifero.

## 🚀 Installation

1. Premi il pulsante **Aggiungi repository** qui sopra, oppure aggiungi tu stesso `https://github.com/DIAZGZA/ha-label-studio-dymo` come repository nello store.
2. Installa **Label Studio** e avvialo.
3. Aprilo dalla barra laterale. La schermata è in inglese, o in spagnolo se Home Assistant è in spagnolo.

Tutto il resto è spiegato in [label_studio/DOCS.it.md](label_studio/DOCS.it.md). La scheda **Documentazione** di Home Assistant è in spagnolo.

> Questo repository **compila il componente dal codice sorgente**: la prima installazione richiede qualche minuto sul tuo dispositivo.

## 🖨️ Come collegare la stampante

| Collegamento | Per cosa |
|---|---|
| 🔌 **Direct USB** | La DYMO collegata via USB al tuo Home Assistant. Il caso normale. |
| 🌐 **Network (print server)** | La DYMO in rete dietro un **DYMO LabelWriter Print Server** o un altro server di stampa: le etichette arrivano in TCP grezzo alla **porta 9100**. |
| 🧩 **CUPS** | Tramite una coda CUPS che hai già. |

Per la rete: in **Printer settings → Connection** scegli **Network (print server)**, inserisci l'**IP** della stampante e lascia la **porta 9100**. È consigliato un **IP fisso** per il server di stampa.

## ✨ Funzioni

- 🎨 **Editor** con anteprima dal vivo, cinque caratteri e testo che va a capo, si sillaba e si adatta all'etichetta.
- 🔎 **Icone, emoji e codici QR**: cerca tra tutte le Material Design Icons; metti l'immagine a sinistra, a destra, sopra o sotto.
- 🧮 **Etichette dinamiche**: date inserite al momento della stampa e template di Home Assistant come `{{ states('sensor.freezer_temperature') }}`.
- 🔘 **Pulsanti di stampa in Home Assistant**: ogni modello diventa un pulsante (tramite MQTT discovery).
- 📏 **Tutti i formati LabelWriter 400/450**, con preferiti e correzione di stampa per etichetta.
- 🌐 **Stampante di rete**: stampa su una DYMO in rete, o condividi la tua DYMO USB con computer e telefoni (Bonjour/AirPrint).
- 🌗 **Come nativa**: l'interfaccia segue il tema di Home Assistant, modalità scura inclusa.

## ✅ Da sapere

- Serve Home Assistant **OS** o **Supervised** (Container e Core non hanno componenti aggiuntivi), su **amd64** o **aarch64** (ad es. un Raspberry Pi 4 o 5).
- Stampanti compatibili: DYMO **LabelWriter serie 400 e 450**. La 4XL e la serie 550 no (testina o protocollo diversi).
- I pulsanti di stampa richiedono un **broker MQTT**; se è installato **Mosquitto**, viene usato automaticamente.

## 🙏 Crediti

Un fork di [**madeby0203/ha-label-studio**](https://github.com/madeby0203/ha-label-studio) (MIT), con in più la **stampa in rete verso un print server DYMO**. Grazie al progetto originale.

## Licenza

[MIT](LICENSE)
