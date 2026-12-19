<p align="center">
  <img src="images/logo.png" alt="Label Studio for Home Assistant" width="560">
</p>

<p align="center">
  <b>Créez et imprimez des étiquettes sur une DYMO LabelWriter, depuis Home Assistant.</b><br>
  En USB ou <b>sur le réseau</b>, avec un <i>DYMO LabelWriter Print Server</i>.
</p>

<p align="center">
  <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/releases"><img src="https://img.shields.io/github/v/release/DIAZGZA/ha-label-studio-dymo?label=version&logo=homeassistant&logoColor=white&color=0b7fdc" alt="version"></a>
  <img src="https://img.shields.io/badge/arch-aarch64%20%7C%20amd64-555" alt="architectures">
  <img src="https://img.shields.io/badge/license-MIT-informational" alt="license">
</p>

<p align="center">
  <a href="https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FDIAZGZA%2Fha-label-studio-dymo"><img src="https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg" alt="Ajouter le dépôt à mon Home Assistant"></a>
</p>

<p align="center"><a href="README.md">🇪🇸 Español</a> · <a href="README.en.md">🇬🇧 English</a> · <b>🇫🇷 Français</b> · <a href="README.it.md">🇮🇹 Italiano</a> · <a href="README.de.md">🇩🇪 Deutsch</a> · <a href="README.pt.md">🇵🇹 Português</a></p>

---

Label Studio est un module complémentaire Home Assistant pour les imprimantes **DYMO LabelWriter**. Créez des étiquettes avec **aperçu en direct**, enregistrez-les comme modèles et imprimez-les depuis un bouton du tableau de bord, une automatisation ou un interrupteur près du réfrigérateur.

## 🚀 Installation

1. Cliquez sur le bouton **Ajouter le dépôt** ci-dessus, ou ajoutez vous-même `https://github.com/DIAZGZA/ha-label-studio-dymo` comme dépôt dans la boutique.
2. Installez **Label Studio** et démarrez-le.
3. Ouvrez-le depuis la barre latérale. L'écran est en anglais, ou en espagnol si Home Assistant est en espagnol.

Tout le reste est expliqué dans [label_studio/DOCS.fr.md](label_studio/DOCS.fr.md). L'onglet **Documentation** de Home Assistant est en espagnol.

> Ce dépôt **compile le module depuis le code source** : la première installation prend quelques minutes sur votre machine.

## 🖨️ Connexion de l'imprimante

| Connexion | Utilisation |
|---|---|
| 🔌 **Direct USB** | La DYMO branchée en USB à votre Home Assistant. Le cas habituel. |
| 🌐 **Network (print server)** | La DYMO sur le réseau derrière un **DYMO LabelWriter Print Server** ou un autre serveur d'impression : les étiquettes sont envoyées en TCP brut au **port 9100**. |
| 🧩 **CUPS** | Par une file CUPS que vous avez déjà. |

Pour le réseau : dans **Printer settings → Connection**, choisissez **Network (print server)**, saisissez l'**IP** de l'imprimante et laissez le **port 9100**. Une **IP fixe** est conseillée pour le serveur d'impression.

## ✨ Fonctions

- 🎨 **Éditeur** avec aperçu en direct, cinq polices et un texte qui passe à la ligne, se coupe et s'adapte à l'étiquette.
- 🔎 **Icônes, emojis et codes QR** : cherchez parmi tous les Material Design Icons ; placez l'image à gauche, à droite, au-dessus ou en dessous.
- 🧮 **Étiquettes dynamiques** : dates remplies à l'impression et modèles Home Assistant comme `{{ states('sensor.freezer_temperature') }}`.
- 🔘 **Boutons d'impression dans Home Assistant** : chaque modèle devient un bouton (par MQTT discovery).
- 📏 **Tous les formats LabelWriter 400/450**, avec favoris et correction d'impression par étiquette.
- 🌐 **Imprimante réseau** : imprimez sur une DYMO du réseau, ou partagez votre DYMO USB avec vos ordinateurs et téléphones (Bonjour/AirPrint).
- 🌗 **Comme chez soi** : l'interface suit votre thème Home Assistant, mode sombre compris.

## ✅ Bon à savoir

- Nécessite Home Assistant **OS** ou **Supervised** (pas de modules sous Container ni Core), en **amd64** ou **aarch64** (p. ex. un Raspberry Pi 4 ou 5).
- Imprimantes compatibles : DYMO **LabelWriter séries 400 et 450**. La 4XL et la série 550 ne le sont pas (tête ou protocole différents).
- Les boutons d'impression nécessitent un **broker MQTT** ; le module **Mosquitto** est utilisé automatiquement s'il est installé.

## 🙏 Crédits

Un fork de [**madeby0203/ha-label-studio**](https://github.com/madeby0203/ha-label-studio) (MIT), avec l'**impression réseau vers un serveur DYMO** en plus. Merci au projet d'origine.

## Licence

[MIT](LICENSE)
