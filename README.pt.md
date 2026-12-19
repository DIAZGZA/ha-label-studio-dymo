<p align="center">
  <img src="images/logo.png" alt="Label Studio for Home Assistant" width="560">
</p>

<p align="center">
  <b>Cria e imprime etiquetas numa DYMO LabelWriter, a partir do Home Assistant.</b><br>
  Por USB ou <b>na rede</b>, com um <i>DYMO LabelWriter Print Server</i>.
</p>

<p align="center">
  <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/releases"><img src="https://img.shields.io/github/v/release/DIAZGZA/ha-label-studio-dymo?label=version&logo=homeassistant&logoColor=white&color=0b7fdc" alt="version"></a>
  <img src="https://img.shields.io/badge/arch-aarch64%20%7C%20amd64-555" alt="architectures">
  <img src="https://img.shields.io/badge/license-MIT-informational" alt="license">
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha-label-studio-dymo"><img src="https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg" alt="Adicionar o repositório ao meu Home Assistant"></a>
</p>

<p align="center"><a href="README.md">🇪🇸 Español</a> · <a href="README.en.md">🇬🇧 English</a> · <a href="README.fr.md">🇫🇷 Français</a> · <a href="README.it.md">🇮🇹 Italiano</a> · <a href="README.de.md">🇩🇪 Deutsch</a> · <b>🇵🇹 Português</b></p>

---

O Label Studio é um add-on do Home Assistant para impressoras **DYMO LabelWriter**. Cria etiquetas com **pré-visualização em direto**, guarda-as como modelos e imprime-as a partir de um botão do painel, de uma automação ou de um interruptor junto ao frigorífico.

## 🚀 Installation

1. Carrega no botão **Adicionar repositório** acima, ou adiciona tu `https://github.com/DIAZGZA/ha-label-studio-dymo` como repositório na loja.
2. Instala o **Label Studio** e inicia-o.
3. Abre-o na barra lateral. O ecrã está em inglês, ou em espanhol se o Home Assistant estiver em espanhol.

Tudo o resto está em [label_studio/DOCS.pt.md](label_studio/DOCS.pt.md). O separador **Documentação** do Home Assistant está em espanhol.

> Este repositório **compila o add-on a partir do código-fonte**, por isso a primeira instalação demora alguns minutos no teu equipamento.

## 🖨️ Como ligas a impressora

| Ligação | Para quê |
|---|---|
| 🔌 **Direct USB** | A DYMO ligada por USB ao teu Home Assistant. O caso normal. |
| 🌐 **Network (print server)** | A DYMO na rede atrás de um **DYMO LabelWriter Print Server** ou de outro servidor de impressão: as etiquetas seguem por TCP em bruto para a **porta 9100**. |
| 🧩 **CUPS** | Através de uma fila CUPS que já tenhas. |

Para a rede: em **Printer settings → Connection** escolhe **Network (print server)**, escreve o **IP** da impressora e deixa a **porta 9100**. Convém que o servidor de impressão tenha um **IP fixo**.

## ✨ Funções

- 🎨 **Editor** com pré-visualização em direto, cinco tipos de letra e texto que muda de linha, divide palavras e se ajusta à etiqueta.
- 🔎 **Ícones, emojis e códigos QR**: procura em todos os Material Design Icons; coloca a imagem à esquerda, à direita, em cima ou em baixo.
- 🧮 **Etiquetas dinâmicas**: datas preenchidas ao imprimir e templates do Home Assistant como `{{ states('sensor.freezer_temperature') }}`.
- 🔘 **Botões de impressão no Home Assistant**: cada modelo torna-se um botão (por MQTT discovery).
- 📏 **Todos os tamanhos LabelWriter 400/450**, com favoritos e correção de impressão por etiqueta.
- 🌐 **Impressora de rede**: imprime numa DYMO da rede, ou partilha a tua DYMO USB com computadores e telemóveis (Bonjour/AirPrint).
- 🌗 **Como se fosse nativa**: a interface segue o tema do teu Home Assistant, incluindo o modo escuro.

## ✅ Convém saber

- Requer Home Assistant **OS** ou **Supervised** (Container e Core não têm add-ons), em **amd64** ou **aarch64** (p. ex. um Raspberry Pi 4 ou 5).
- Impressoras compatíveis: DYMO **LabelWriter das séries 400 e 450**. A 4XL e a série 550 não (cabeça ou protocolo diferentes).
- Os botões de impressão precisam de um **broker MQTT**; se o **Mosquitto** estiver instalado, é usado automaticamente.

## 🙏 Créditos

Um fork de [**madeby0203/ha-label-studio**](https://github.com/madeby0203/ha-label-studio) (MIT), com **impressão em rede para um servidor DYMO**. Obrigado ao projeto original.

## Licença

[MIT](LICENSE)
