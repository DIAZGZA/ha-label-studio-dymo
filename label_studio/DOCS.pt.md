# Label Studio

<a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.md">🇪🇸 Español</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.en.md">🇬🇧 English</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.fr.md">🇫🇷 Français</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.it.md">🇮🇹 Italiano</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.de.md">🇩🇪 Deutsch</a> · <b>🇵🇹 Português</b>

Cria e imprime etiquetas numa **DYMO LabelWriter** a partir do Home Assistant, por **USB** ou na **rede** (por exemplo, com um *DYMO LabelWriter Print Server*).

## Requisitos

- Home Assistant **OS** ou **Supervised** (as instalações Container e Core não têm add-ons).
- Uma DYMO **LabelWriter da série 400 ou 450**. A 4XL e a série 550 usam outra cabeça ou outro protocolo e não são compatíveis.
- Ligação por **USB**, ou por **rede** através de um servidor de impressão na porta 9100 (raw/AppSocket).
- Para os botões de impressão no Home Assistant: um **broker MQTT** e a integração MQTT. O add-on **Mosquitto broker** é usado automaticamente.

## Primeiros passos

1. Liga a LabelWriter (por USB ou ao servidor de impressão) e inicia este add-on.
2. Abre o **Label Studio** na barra lateral.
3. Carrega na **roda dentada** em cima à direita. Escolhe a **Connection** (ver abaixo), marca os tamanhos que usas, escolhe o predefinido e guarda.
4. Escreve um texto, vê a pré-visualização e carrega em **Print**.

O ecrã segue o tema do Home Assistant, incluindo o modo escuro. Está em espanhol se o Home Assistant estiver, e em inglês nos outros casos; por isso este manual usa os nomes em inglês.

## 🖨️ Ligar a impressora

Em **Printer settings → Connection**:

| Ligação | Quando usar |
|---|---|
| **Direct USB** | A DYMO está ligada por USB ao teu Home Assistant. É o normal. |
| **Network (print server)** | A DYMO está na rede atrás de um servidor de impressão, de uma caixa ou de um router com porta USB. |
| **CUPS** | Imprimes através de uma fila CUPS já configurada. |

### Impressora de rede (DYMO LabelWriter Print Server)

As etiquetas seguem por **TCP em bruto para a porta 9100** (AppSocket/JetDirect), que é como esse aparelho imprime.

1. Descobre o **IP** do servidor de impressão. Convém que seja **fixo**, para não mudar.
2. Em **Connection** escolhe **Network (print server)**.
3. Escreve o **endereço IP** e deixa a **porta** em **9100**.
4. Guarda e imprime uma etiqueta de teste.

> Uma impressora de rede já é partilhada pelo seu próprio servidor, por isso «Share this printer on the network» só está disponível com **Direct USB**.

## Criar uma etiqueta

- **Texto:** uma linha por fila. As linhas longas mudam de linha e o texto cresce até encher a etiqueta. As palavras demasiado longas dividem-se por sílabas; escolhe o idioma do texto em **Hyphenation**.
- **Tipo de letra, espessura e alinhamento:** Roboto, Roboto Condensed (cabe mais texto), DejaVu Sans, DejaVu Serif ou DejaVu Sans Mono; negrito ou normal; à esquerda, ao centro ou à direita.
- **Tamanho do texto:** *Auto* torna-o tão grande quanto possível. Um tamanho em pontos só se reduz quando não cabe.
- **Imagem:** *None*, *Icon* ou *QR code*, no máximo uma por etiqueta.
  - Ícones: procura em todos os [Material Design Icons](https://pictogrammers.com/library/mdi/), escreve `mdi:nome` ou cola um emoji.
  - Códigos QR: qualquer texto ou URL.
  - **Position** coloca a imagem à esquerda, à direita, acima ou abaixo do texto; **Size** ajusta o tamanho.
- **Data:** nenhuma, *Today, when printed* (a de hoje, ao imprimir) ou uma data fixa, no formato que quiseres.
- **Advanced:** margens do ícone e do texto, e o espaço entre ambos, em mm.

### Templates do Home Assistant

O texto e os QR aceitam [templates do Home Assistant](https://www.home-assistant.io/docs/configuration/templating/). São preenchidos ao imprimir, também a partir de um botão ou de uma automação, e a pré-visualização mostra o resultado:

| Template | Imprime |
|---|---|
| `{{ now().strftime('%d-%m-%Y') }}` | a data de hoje |
| `{{ now().strftime('%H:%M') }}` | a hora atual |
| `{{ (now() + timedelta(days=3)).strftime('%d-%m') }}` | a data daqui a 3 dias |
| `{{ states('sensor.temperatura_congelador') }}` | o estado de uma entidade |

Carrega em **Use Home Assistant templates** por baixo do campo de texto para veres estes exemplos.

## Tamanhos, favoritos e correção de impressão

Estão incluídos os 55 tamanhos do controlador DYMO LabelWriter 400/450. Em **Printer settings → Label sizes**:

- **Marca os favoritos.** Só estes aparecem no ecrã e são oferecidos aos outros computadores quando partilhas a impressora.
- **Default label:** a que fica escolhida ao abrir e ao imprimir pela rede.
- **Print correction:** se um tamanho sair descentrado, corrige-o em mm. Horizontal **+** move para a direita; vertical **−** move para cima. Se as 11354 saírem 2 mm abaixo, põe a correção vertical em −2.

As correções aplicam-se a tudo o que este add-on imprime. A pré-visualização continua a mostrar a etiqueta tal como foi desenhada.

## Modelos e botões do Home Assistant

Carrega em **Save as template** para guardares uma etiqueta. Com MQTT, cada modelo torna-se um **botão** no Home Assistant, no dispositivo **Label Studio**. Ao carregar nele, imprime o modelo com as datas e os valores desse momento. O sensor **Last print** mostra o resultado da última impressão feita a partir do Home Assistant.

O MQTT configura-se sozinho com o add-on **Mosquitto broker**. Para outro broker, preenche as opções MQTT no separador **Configuração**. O cartão **Templates** indica se a ligação funciona.

Para um botão no painel, adiciona um cartão **Botão** com a entidade do modelo. Em automações e scripts, usa `button.press`.

### Imprimir a partir de automações

As automações e os scripts podem imprimir qualquer etiqueta publicando um JSON no tópico MQTT `dymo_labels/print`:

```yaml
action: mqtt.publish
data:
  topic: dymo_labels/print
  payload: '{"template": "Aberto", "copies": 2}'
```

`template` imprime esse modelo; qualquer outro campo substitui as suas definições. Sem `template`, o JSON descreve uma etiqueta completa:

```json
{
  "text": "Leite\nAberto {{ now().strftime('%d-%m') }}",
  "label_size": "11354",
  "graphic": "icon",
  "icon": "mdi:fridge",
  "image_position": "left",
  "copies": 1
}
```

| Campo | Valores |
|---|---|
| `text` | O texto; uma linha por `\n`. Aceita templates. |
| `label_size` | Um número de etiqueta DYMO, p. ex. `11354` (57 × 32 mm) ou `99010` (89 × 28 mm). |
| `graphic` | `icon`, `qr` ou vazio para nenhuma imagem. Se faltar, usa-se o ícone, se houver, ou então um QR. |
| `icon` | `mdi:nome` ou um emoji. |
| `qr` | Conteúdo do QR. Aceita templates. |
| `image_position` | `left`, `right`, `top` ou `bottom`. |
| `icon_size` | Tamanho da imagem, 20–100 (% do maior que cabe). |
| `font` | `roboto`, `roboto-condensed`, `dejavu-sans`, `dejavu-serif` ou `dejavu-mono`. |
| `weight` | `bold` ou `regular`. |
| `align` | `left`, `center` ou `right`. |
| `text_size` | Tamanho em pontos; `0` ou ausente para automático. |
| `language` | Divisão de palavras: `es`, `nl_NL`, `en_US`, `de_DE` ou `fr`. |
| `date` | `today` (ao imprimir), uma data como `2026-09-29` ou texto livre. |
| `date_format` | `%d-%m-%Y`, `%d/%m/%Y`, `%Y-%m-%d`, `%d %b %Y` ou `%a %d %b`. |
| `icon_margin`, `text_margin`, `gap` | Espaços em mm. |
| `copies` | Número de etiquetas. |

### O formato «tagged»

Para etiquetas de inventário, `"layout": "tagged"` imprime um desenho fixo: uma aba em cima à esquerda, um título grande, uma linha por baixo, um código numa caixa em baixo à esquerda e um QR em baixo à direita. Pode ser branco sobre preto.

```json
{
  "layout": "tagged",
  "tag": "ITEM",
  "tag_style": "outline",
  "title": "Berbequim sem fios",
  "subtitle": "Cave › Prateleira B",
  "code": "I-0142",
  "qr": "I-0142",
  "invert": false,
  "label_size": "11354"
}
```

| Campo | Valores |
|---|---|
| `tag` | Uma palavra curta em maiúsculas. Opcional. |
| `tag_style` | `filled` (cheio) ou `outline` (contorno). |
| `title` | O texto principal, tão grande quanto caiba em duas linhas no máximo. Um título com `·` muda de linha depois do ponto. |
| `subtitle` | Uma linha mais pequena por baixo do título; encurta-se com … se não couber. |
| `code` | Um código curto, impresso numa caixa. |
| `qr` | Conteúdo do QR. |
| `invert` | `true` imprime branco sobre preto; o QR mantém o fundo branco para continuar legível. |

O título usa Bricolage Grotesque; a aba e o subtítulo, Figtree (ambas incluídas, licença SIL Open Font); o código, DejaVu Sans Mono. Os restantes campos do formato normal são ignorados.

## Partilhar a DYMO USB na rede

Com a ligação **Direct USB**, computadores e telemóveis podem imprimir na tua DYMO como em qualquer impressora. Ativa **Share this printer on the network** em **Printer settings**. Está desligado por predefinição.

Anuncia-se por **Bonjour/AirPrint** como **DYMO LabelWriter**, por isso macOS, iOS, Windows e Linux encontram-na. Para a adicionares à mão, usa o endereço que aparece nas definições, do tipo `ipp://192.168.1.10:631/printers/DYMO`. Os computadores podem escolher entre os teus tamanhos favoritos.

Para isso, o add-on usa a rede do anfitrião. A sua página web só responde através do Home Assistant, que lhe atribui uma porta livre, por isso os outros computadores não a podem abrir.

Se a porta **631** já estiver ocupada, por exemplo por outro servidor CUPS, muda **Shared printer port** no separador **Configuração** e reinicia o add-on. Os computadores onde adicionaste a impressora à mão precisam do novo endereço.

## Configuração

Quase tudo se ajusta no ecrã, em **Printer settings**. O separador **Configuração** do add-on tem:

| Opção | Descrição |
|---|---|
| **Printer connection** (`backend`) | `direct`: o dispositivo USB abaixo. `network`: um servidor de impressão DYMO. `cups`: uma fila CUPS. |
| **USB device** (`device`) | Normalmente `/dev/usb/lp0`. Só com a ligação direta. |
| **Network printer address** (`printer_host`) | IP da DYMO, p. ex. `192.168.1.50`. Só com a ligação de rede. |
| **Network printer port** (`printer_port`) | Porta raw, **9100** num DYMO LabelWriter Print Server. |
| **CUPS printer name** (`cups_printer`) | Para a ligação `cups` ou o recurso ao CUPS. |
| **Fall back to CUPS** (`fallback_cups`) | Tenta o CUPS se a impressão USB falhar. |
| **Shared printer port** (`share_port`) | Porta onde imprimem os outros computadores quando partilhas a DYMO USB. Predefinição: **631**. Reinicia depois de a mudares. |
| **MQTT broker, port, username, password** | O teu broker, para os botões. Deixa vazio para usar o Mosquitto. |

## Problemas

- **«USB printer device does not exist»:** confirma que a impressora está acesa e ligada, e reinicia o add-on. Costuma ser `/dev/usb/lp0`; uma segunda impressora USB pode ser `/dev/usb/lp1`.
- **«Could not reach the network printer…»:** verifica o IP e a porta (9100), se o servidor está aceso e na mesma rede, e se nenhuma firewall ou VLAN o bloqueia.
- **Etiquetas demasiado altas, baixas ou descentradas:** define uma correção para esse tamanho.
- **Não há botões no Home Assistant:** vê o cartão **Templates**. Se não houver ligação MQTT, verifica as opções MQTT e o registo do add-on.
- **«port 631 cannot be used»:** outro programa usa essa porta. Muda **Shared printer port** em **Configuração** e reinicia.
- **Os computadores não encontram a impressora partilhada:** vê o estado em **Printer settings → Network printer**. O Bonjour só funciona dentro da mesma rede (VLAN); se não, adiciona-a pelo endereço.

## Apoio

Conta os problemas e as ideias no [GitHub](https://github.com/DIAZGZA/ha-label-studio-dymo/issues).
