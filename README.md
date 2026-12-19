<p align="center">
  <img src="images/logo.png" alt="Label Studio for Home Assistant" width="560">
</p>

<p align="center">
  <b>Diseña e imprime etiquetas en una DYMO LabelWriter desde Home Assistant.</b><br>
  Por USB o <b>en la red</b>, con un <i>DYMO LabelWriter Print Server</i>.
</p>

<p align="center">
  <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/releases"><img src="https://img.shields.io/github/v/release/DIAZGZA/ha-label-studio-dymo?label=versión&logo=homeassistant&logoColor=white&color=0b7fdc" alt="versión"></a>
  <img src="https://img.shields.io/badge/arch-aarch64%20%7C%20amd64-555" alt="arquitecturas">
  <img src="https://img.shields.io/badge/licencia-MIT-informational" alt="licencia">
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha-label-studio-dymo"><img src="https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg" alt="Añadir el repositorio a mi Home Assistant"></a>
</p>

<p align="center"><b>🇪🇸 Español</b> · <a href="README.en.md">🇬🇧 English</a> · <a href="README.fr.md">🇫🇷 Français</a> · <a href="README.it.md">🇮🇹 Italiano</a> · <a href="README.de.md">🇩🇪 Deutsch</a> · <a href="README.pt.md">🇵🇹 Português</a></p>

<p align="center">
  <a href="#-instalación">Instalación</a> ·
  <a href="#️-cómo-conectas-la-impresora">Conexión</a> ·
  <a href="#-funciones">Funciones</a> ·
  <a href="#-botones-en-home-assistant">Botones</a> ·
  <a href="#-qué-debes-saber">Qué debes saber</a> ·
  <a href="#-créditos">Créditos</a>
</p>

---

Label Studio es un complemento de Home Assistant para impresoras **DYMO LabelWriter**. Diseña etiquetas con **vista previa en vivo**, guárdalas como plantillas e imprímelas desde un botón del panel, una automatización o un interruptor junto a la nevera.

## 🚀 Instalación

1. Pulsa el botón **«Añadir el repositorio»** de arriba, o añade a mano `https://github.com/DIAZGZA/ha-label-studio-dymo` como repositorio en la tienda de complementos.
2. Instala **Label Studio** y arráncalo.
3. Ábrelo desde la barra lateral.

La pestaña **Documentación** del complemento lo explica todo; también está en [label_studio/DOCS.md](label_studio/DOCS.md).

> Este repositorio **compila el complemento desde el código**, así que la primera instalación tarda unos minutos mientras se construye en tu equipo.

## 🖨️ Cómo conectas la impresora

| Conexión | Para qué |
|---|---|
| 🔌 **USB directa** | La DYMO enchufada por USB a tu Home Assistant. Lo normal. |
| 🌐 **Red (print server)** | La DYMO en la red detrás de un **DYMO LabelWriter Print Server** u otro servidor de impresión: le llegan las etiquetas por TCP en bruto al **puerto 9100**. |
| 🧩 **CUPS** | A través de una cola de CUPS que ya tengas. |

Para la red: en **Ajustes de impresora → Conexión** elige **Red (print server)**, pon la **IP** de la impresora y deja el **puerto 9100**. Conviene que la IP del print server sea **fija**.

## ✨ Funciones

| | |
|---|---|
| 🎨 **Diseñador** | Vista previa en vivo, cinco fuentes y texto que se parte, divide por sílabas y se ajusta al tamaño de la etiqueta. |
| 🔎 **Iconos, emojis y QR** | Busca entre todos los Material Design Icons; coloca la imagen a izquierda, derecha, arriba o abajo. |
| 🧮 **Etiquetas dinámicas** | Fechas al imprimir y plantillas de Home Assistant, como `{{ states('sensor.temperatura_congelador') }}`. |
| 🔘 **Botones en Home Assistant** | Cada plantilla es un botón (por MQTT discovery), listo para paneles y automatizaciones. |
| 📏 **Todos los tamaños 400/450** | Con favoritos y corrección de impresión por etiqueta. |
| 🌐 **Impresora en red** | Imprime a una DYMO de la red, o comparte tu DYMO USB con tus ordenadores y móviles (Bonjour/AirPrint). |
| 🌗 **Se siente nativo** | La interfaz sigue tu tema de Home Assistant, modo oscuro incluido. |

## 🔘 Botones en Home Assistant

Guarda una etiqueta como **plantilla** y, con MQTT configurado, aparece como un **botón** en el dispositivo *Label Studio*. También puedes imprimir desde una automatización publicando un JSON en el tema `dymo_labels/print`. Todo ello, con ejemplos, en la [documentación](label_studio/DOCS.md).

## ✅ Qué debes saber

- Necesitas Home Assistant **OS** o **Supervised** (en Container o Core no hay complementos), en **amd64** o **aarch64** (p. ej. una Raspberry Pi 4 o 5).
- Impresoras compatibles: DYMO **LabelWriter serie 400 o 450**. La 4XL y la serie 550 no (otro cabezal/protocolo).
- Los botones en Home Assistant necesitan un **broker MQTT**; si tienes el complemento **Mosquitto**, se usa solo.

## 🛠️ Desarrollo

El complemento está en [label_studio](label_studio). Pruebas:

```sh
pip install -r label_studio/requirements.txt pytest
pytest tests
```

Para dibujar una etiqueta sin Home Assistant, usa `label_studio/render_png.py`. Sube `version` en [label_studio/config.yaml](label_studio/config.yaml) y añade una entrada al [historial](label_studio/CHANGELOG.md) en cada versión, para que Home Assistant ofrezca la actualización.

## 🙏 Créditos

Fork de [**madeby0203/ha-label-studio**](https://github.com/madeby0203/ha-label-studio) (MIT), al que se le ha añadido la **conexión por red con un DYMO print server**. Gracias al proyecto original por la base.

## Licencia

[MIT](LICENSE)
