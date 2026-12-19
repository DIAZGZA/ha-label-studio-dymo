<p align="center">
  <img src="images/logo.png" alt="Label Studio for Home Assistant" width="560">
</p>

<p align="center">
  <b>Design and print labels on a DYMO LabelWriter, from Home Assistant.</b><br>
  Over USB or <b>on the network</b>, with a <i>DYMO LabelWriter Print Server</i>.
</p>

<p align="center">
  <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/releases"><img src="https://img.shields.io/github/v/release/DIAZGZA/ha-label-studio-dymo?label=version&logo=homeassistant&logoColor=white&color=0b7fdc" alt="version"></a>
  <img src="https://img.shields.io/badge/arch-aarch64%20%7C%20amd64-555" alt="architectures">
  <img src="https://img.shields.io/badge/license-MIT-informational" alt="license">
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha-label-studio-dymo"><img src="https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg" alt="Add the repository to my Home Assistant"></a>
</p>

<p align="center"><a href="README.md">🇪🇸 Español</a> · <b>🇬🇧 English</b> · <a href="README.fr.md">🇫🇷 Français</a> · <a href="README.it.md">🇮🇹 Italiano</a> · <a href="README.de.md">🇩🇪 Deutsch</a> · <a href="README.pt.md">🇵🇹 Português</a></p>

---

Label Studio is a Home Assistant add-on for **DYMO LabelWriter** printers. Design labels with a **live preview**, save them as templates, and print them from a dashboard button, an automation or a switch next to the fridge.

## 🚀 Installation

1. Click the **Add repository** button above, or add `https://github.com/DIAZGZA/ha-label-studio-dymo` as a repository in the add-on store yourself.
2. Install **Label Studio** and start it.
3. Open it from the sidebar.

The add-on's **Documentation** tab explains everything else; it is also in [label_studio/DOCS.en.md](label_studio/DOCS.en.md).

> This repository **builds the add-on from source**, so the first install takes a few minutes while it builds on your machine.

## 🖨️ How you connect the printer

| Connection | For |
|---|---|
| 🔌 **Direct USB** | The DYMO plugged into your Home Assistant by USB. The usual case. |
| 🌐 **Network (print server)** | The DYMO on the network behind a **DYMO LabelWriter Print Server** or another print server: labels are sent over raw TCP to **port 9100**. |
| 🧩 **CUPS** | Through a CUPS queue you already have. |

For the network: under **Printer settings → Connection** choose **Network (print server)**, enter the printer's **IP** and leave the **port at 9100**. A **static IP** for the print server is recommended.

## ✨ Features

- 🎨 **Designer** with a live preview, five fonts, and text that wraps, hyphenates and resizes to fit.
- 🔎 **Icons, emoji and QR codes**: search every Material Design Icon; place the image left, right, above or below.
- 🧮 **Dynamic labels**: dates filled in at print time and Home Assistant templates such as `{{ states('sensor.freezer_temperature') }}`.
- 🔘 **Print buttons in Home Assistant**: every template becomes a button (via MQTT discovery).
- 📏 **Every LabelWriter 400/450 size**, with favourites and per-label print corrections.
- 🌐 **Network printer**: print to a DYMO on the network, or share your USB DYMO with your computers and phones (Bonjour/AirPrint).
- 🌗 **Feels native**: the interface follows your Home Assistant theme, dark mode included.

## ✅ Good to know

- Needs Home Assistant **OS** or **Supervised** (no add-ons on Container or Core), on **amd64** or **aarch64** (e.g. a Raspberry Pi 4 or 5).
- Supported printers: DYMO **LabelWriter 400 or 450 series**. The 4XL and the 550 series are not (different head/protocol).
- Print buttons need an **MQTT broker**; the **Mosquitto** add-on is used automatically if installed.

## 🙏 Credits

A fork of [**madeby0203/ha-label-studio**](https://github.com/madeby0203/ha-label-studio) (MIT), with **network printing to a DYMO print server** added. Thanks to the original project for the base.

## License

[MIT](LICENSE)
