<p align="center">
  <img src="images/logo.png" alt="Label Studio for Home Assistant" width="560">
</p>

<p align="center">
  <b>Etiketten auf einem DYMO LabelWriter gestalten und drucken, direkt aus Home Assistant.</b><br>
  Über USB oder <b>im Netzwerk</b>, mit einem <i>DYMO LabelWriter Print Server</i>.
</p>

<p align="center">
  <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/releases"><img src="https://img.shields.io/github/v/release/DIAZGZA/ha-label-studio-dymo?label=version&logo=homeassistant&logoColor=white&color=0b7fdc" alt="version"></a>
  <img src="https://img.shields.io/badge/arch-aarch64%20%7C%20amd64-555" alt="architectures">
  <img src="https://img.shields.io/badge/license-MIT-informational" alt="license">
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha-label-studio-dymo"><img src="https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg" alt="Repository zu meinem Home Assistant hinzufügen"></a>
</p>

<p align="center"><a href="README.md">🇪🇸 Español</a> · <a href="README.en.md">🇬🇧 English</a> · <a href="README.fr.md">🇫🇷 Français</a> · <a href="README.it.md">🇮🇹 Italiano</a> · <b>🇩🇪 Deutsch</b> · <a href="README.pt.md">🇵🇹 Português</a></p>

---

Label Studio ist ein Home-Assistant-Add-on für Drucker der Reihe **DYMO LabelWriter**. Gestalte Etiketten mit **Live-Vorschau**, speichere sie als Vorlagen und drucke sie über einen Dashboard-Knopf, eine Automation oder einen Schalter neben dem Kühlschrank.

## 🚀 Installation

1. Klicke oben auf den Knopf **Repository hinzufügen** oder trage `https://github.com/DIAZGZA/ha-label-studio-dymo` selbst als Repository im Store ein.
2. Installiere **Label Studio** und starte es.
3. Öffne es über die Seitenleiste. Die Oberfläche ist auf Englisch, oder auf Spanisch, wenn Home Assistant auf Spanisch läuft.

Alles Weitere steht in [label_studio/DOCS.de.md](label_studio/DOCS.de.md). Der Reiter **Dokumentation** in Home Assistant ist auf Spanisch.

> Dieses Repository **baut das Add-on aus dem Quellcode**. Die erste Installation dauert deshalb einige Minuten.

## 🖨️ So schließt du den Drucker an

| Verbindung | Wofür |
|---|---|
| 🔌 **Direct USB** | Der DYMO hängt per USB an deinem Home Assistant. Der Normalfall. |
| 🌐 **Network (print server)** | Der DYMO im Netzwerk hinter einem **DYMO LabelWriter Print Server** oder einem anderen Druckserver: Die Etiketten gehen als rohes TCP an **Port 9100**. |
| 🧩 **CUPS** | Über eine vorhandene CUPS-Warteschlange. |

Für das Netzwerk: Wähle unter **Printer settings → Connection** die Option **Network (print server)**, trage die **IP** des Druckers ein und lass den **Port auf 9100**. Für den Druckserver empfiehlt sich eine **feste IP**.

## ✨ Funktionen

- 🎨 **Editor** mit Live-Vorschau, fünf Schriften und Text, der umbricht, trennt und sich der Größe anpasst.
- 🔎 **Symbole, Emojis und QR-Codes**: Durchsuche alle Material Design Icons; setze das Bild links, rechts, oben oder unten.
- 🧮 **Dynamische Etiketten**: Datum beim Drucken eingesetzt und Home-Assistant-Templates wie `{{ states('sensor.freezer_temperature') }}`.
- 🔘 **Druckknöpfe in Home Assistant**: Jede Vorlage wird zu einem Knopf (über MQTT Discovery).
- 📏 **Alle Größen für LabelWriter 400/450**, mit Favoriten und Druckkorrektur je Etikett.
- 🌐 **Netzwerkdrucker**: Drucke auf einem DYMO im Netzwerk oder teile deinen USB-DYMO mit Computern und Handys (Bonjour/AirPrint).
- 🌗 **Wie aus einem Guss**: Die Oberfläche folgt deinem Home-Assistant-Theme, auch im Dunkelmodus.

## ✅ Gut zu wissen

- Benötigt Home Assistant **OS** oder **Supervised** (keine Add-ons bei Container oder Core), auf **amd64** oder **aarch64** (z. B. Raspberry Pi 4 oder 5).
- Unterstützte Drucker: DYMO **LabelWriter der Serien 400 und 450**. Der 4XL und die Serie 550 nicht (anderer Druckkopf oder anderes Protokoll).
- Die Druckknöpfe brauchen einen **MQTT-Broker**; ist **Mosquitto** installiert, wird es automatisch verwendet.

## 🙏 Danksagung

Ein Fork von [**madeby0203/ha-label-studio**](https://github.com/madeby0203/ha-label-studio) (MIT), ergänzt um den **Netzwerkdruck über einen DYMO-Druckserver**. Danke an das Originalprojekt.

## Lizenz

[MIT](LICENSE)
