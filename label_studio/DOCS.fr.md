# Label Studio

<a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.md">🇪🇸 Español</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.en.md">🇬🇧 English</a> · <b>🇫🇷 Français</b> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.it.md">🇮🇹 Italiano</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.de.md">🇩🇪 Deutsch</a> · <a href="https://github.com/DIAZGZA/ha-label-studio-dymo/blob/main/label_studio/DOCS.pt.md">🇵🇹 Português</a>

Créez et imprimez des étiquettes sur une **DYMO LabelWriter** depuis Home Assistant, en **USB** ou sur le **réseau** (par exemple avec un *DYMO LabelWriter Print Server*).

## Prérequis

- Home Assistant **OS** ou **Supervised** (les installations Container et Core n'ont pas de modules complémentaires).
- Une DYMO **LabelWriter série 400 ou 450**. La 4XL et la série 550 utilisent une autre tête ou un autre protocole et ne sont pas compatibles.
- Une connexion **USB**, ou **réseau** via un serveur d'impression sur le port 9100 (raw/AppSocket).
- Pour les boutons d'impression dans Home Assistant : un **broker MQTT** et l'intégration MQTT. Le module **Mosquitto broker** est utilisé automatiquement.

## Premiers pas

1. Branchez la LabelWriter (en USB ou sur votre serveur d'impression) et démarrez ce module.
2. Ouvrez **Label Studio** dans la barre latérale.
3. Cliquez sur la **roue dentée** en haut à droite. Choisissez la **Connection** (voir plus bas), cochez les formats que vous utilisez, choisissez celui par défaut et enregistrez.
4. Saisissez un texte, regardez l'aperçu et cliquez sur **Print**.

L'écran suit le thème de Home Assistant, mode sombre compris. Il est en espagnol si Home Assistant l'est, sinon en anglais : ce manuel cite donc les noms anglais.

## 🖨️ Connecter l'imprimante

Dans **Printer settings → Connection** :

| Connexion | Quand l'utiliser |
|---|---|
| **Direct USB** | La DYMO est branchée en USB à votre Home Assistant. Le cas habituel. |
| **Network (print server)** | La DYMO est sur le réseau derrière un serveur d'impression, un boîtier ou un routeur avec port USB. |
| **CUPS** | Vous imprimez par une file CUPS déjà configurée. |

### Imprimante réseau (DYMO LabelWriter Print Server)

Les étiquettes sont envoyées en **TCP brut au port 9100** (AppSocket/JetDirect), la méthode de cet appareil.

1. Trouvez l'**IP** du serveur d'impression. Mieux vaut une IP **fixe**, pour qu'elle ne change pas.
2. Dans **Connection**, choisissez **Network (print server)**.
3. Saisissez l'**adresse IP** et laissez le **port** à **9100**.
4. Enregistrez et imprimez une étiquette de test.

> Une imprimante réseau est déjà partagée par son propre serveur : « Share this printer on the network » n'est donc disponible qu'avec **Direct USB**.

## Créer une étiquette

- **Texte :** une ligne par rangée. Les longues lignes sont coupées et le texte grandit jusqu'à remplir l'étiquette. Les mots trop longs sont divisés par syllabes ; choisissez la langue de votre texte dans **Hyphenation**.
- **Police, graisse et alignement :** Roboto, Roboto Condensed (plus de texte), DejaVu Sans, DejaVu Serif ou DejaVu Sans Mono ; gras ou normal ; à gauche, au centre ou à droite.
- **Taille du texte :** *Auto* le rend aussi grand que possible. Une taille en points n'est réduite que si le texte ne tient pas.
- **Image :** *None*, *Icon* ou *QR code*, une seule par étiquette.
  - Icônes : cherchez parmi tous les [Material Design Icons](https://pictogrammers.com/library/mdi/), saisissez `mdi:nom` ou collez un emoji.
  - Codes QR : n'importe quel texte ou URL.
  - **Position** place l'image à gauche, à droite, au-dessus ou en dessous du texte ; **Size** règle sa taille.
- **Date :** aucune, *Today, when printed* (celle du jour, à l'impression) ou une date fixe, au format de votre choix.
- **Advanced :** marges de l'icône et du texte, et espace entre les deux, en mm.

### Templates Home Assistant

Le texte et les codes QR acceptent les [templates Home Assistant](https://www.home-assistant.io/docs/configuration/templating/). Ils sont remplis à l'impression, même depuis un bouton ou une automatisation, et l'aperçu montre le résultat :

| Template | Imprime |
|---|---|
| `{{ now().strftime('%d-%m-%Y') }}` | la date du jour |
| `{{ now().strftime('%H:%M') }}` | l'heure actuelle |
| `{{ (now() + timedelta(days=3)).strftime('%d-%m') }}` | la date dans 3 jours |
| `{{ states('sensor.temperature_congelateur') }}` | l'état d'une entité |

Cliquez sur **Use Home Assistant templates** sous le champ de texte pour voir ces exemples.

## Formats, favoris et correction d'impression

Les 55 formats du pilote DYMO LabelWriter 400/450 sont inclus. Dans **Printer settings → Label sizes** :

- **Cochez vos favoris.** Eux seuls apparaissent à l'écran et sont proposés aux autres ordinateurs quand vous partagez l'imprimante.
- **Default label :** celui choisi au démarrage et pour l'impression en réseau.
- **Print correction :** si un format sort décalé, corrigez-le en mm. Horizontal **+** déplace vers la droite ; vertical **−** vers le haut. Si les 11354 sortent 2 mm trop bas, mettez leur correction verticale à −2.

Les corrections s'appliquent à tout ce qu'imprime ce module. L'aperçu montre toujours l'étiquette telle que conçue.

## Modèles et boutons Home Assistant

Cliquez sur **Save as template** pour conserver une étiquette. Avec MQTT, chaque modèle devient un **bouton** dans Home Assistant, dans l'appareil **Label Studio**. Il imprime le modèle avec les dates et les valeurs du moment. Le capteur **Last print** montre le résultat de la dernière impression lancée depuis Home Assistant.

MQTT se configure tout seul avec le module **Mosquitto broker**. Pour un autre broker, remplissez les options MQTT dans l'onglet **Configuration**. La carte **Templates** indique si la connexion fonctionne.

Pour un bouton dans le tableau de bord, ajoutez une carte **Bouton** avec l'entité du modèle. Dans les automatisations et scripts, utilisez `button.press`.

### Imprimer depuis des automatisations

Les automatisations et scripts peuvent imprimer n'importe quelle étiquette en publiant un JSON dans le sujet MQTT `dymo_labels/print` :

```yaml
action: mqtt.publish
data:
  topic: dymo_labels/print
  payload: '{"template": "Ouvert", "copies": 2}'
```

`template` imprime ce modèle ; tout autre champ remplace ses réglages. Sans `template`, le JSON décrit une étiquette complète :

```json
{
  "text": "Lait\nOuvert {{ now().strftime('%d-%m') }}",
  "label_size": "11354",
  "graphic": "icon",
  "icon": "mdi:fridge",
  "image_position": "left",
  "copies": 1
}
```

| Champ | Valeurs |
|---|---|
| `text` | Le texte ; une ligne par `\n`. Accepte les templates. |
| `label_size` | Un numéro d'étiquette DYMO, p. ex. `11354` (57 × 32 mm) ou `99010` (89 × 28 mm). |
| `graphic` | `icon`, `qr` ou vide pour aucune image. S'il manque, l'icône est utilisée s'il y en a une, sinon un QR. |
| `icon` | `mdi:nom` ou un emoji. |
| `qr` | Contenu du QR. Accepte les templates. |
| `image_position` | `left`, `right`, `top` ou `bottom`. |
| `icon_size` | Taille de l'image, 20–100 (% du maximum possible). |
| `font` | `roboto`, `roboto-condensed`, `dejavu-sans`, `dejavu-serif` ou `dejavu-mono`. |
| `weight` | `bold` ou `regular`. |
| `align` | `left`, `center` ou `right`. |
| `text_size` | Taille en points ; `0` ou absent pour automatique. |
| `language` | Division des mots : `es`, `nl_NL`, `en_US`, `de_DE` ou `fr`. |
| `date` | `today` (à l'impression), une date comme `2026-09-29` ou un texte libre. |
| `date_format` | `%d-%m-%Y`, `%d/%m/%Y`, `%Y-%m-%d`, `%d %b %Y` ou `%a %d %b`. |
| `icon_margin`, `text_margin`, `gap` | Espacements en mm. |
| `copies` | Nombre d'étiquettes. |

### La mise en page « tagged »

Pour l'inventaire, `"layout": "tagged"` imprime une mise en page fixe : un onglet en haut à gauche, un grand titre, une ligne dessous, un code encadré en bas à gauche et un QR en bas à droite. Elle peut être en blanc sur noir.

```json
{
  "layout": "tagged",
  "tag": "ITEM",
  "tag_style": "outline",
  "title": "Perceuse sans fil",
  "subtitle": "Cave › Étagère B",
  "code": "I-0142",
  "qr": "I-0142",
  "invert": false,
  "label_size": "11354"
}
```

| Champ | Valeurs |
|---|---|
| `tag` | Un mot court en majuscules. Facultatif. |
| `tag_style` | `filled` (plein) ou `outline` (contour). |
| `title` | Le texte principal, aussi grand que possible sur deux lignes au plus. Un titre avec `·` est coupé après le point. |
| `subtitle` | Une ligne plus petite sous le titre ; raccourcie avec … si elle ne tient pas. |
| `code` | Un code court, imprimé dans un cadre. |
| `qr` | Contenu du QR. |
| `invert` | `true` imprime en blanc sur noir ; le QR garde son fond blanc pour rester lisible. |

Le titre utilise Bricolage Grotesque ; l'onglet et le sous-titre, Figtree (incluses, licence SIL Open Font) ; le code, DejaVu Sans Mono. Les autres champs de la mise en page normale sont ignorés.

## Partager la DYMO USB sur le réseau

Avec la connexion **Direct USB**, ordinateurs et téléphones peuvent imprimer sur votre DYMO comme sur n'importe quelle imprimante. Activez **Share this printer on the network** dans **Printer settings**. C'est désactivé par défaut.

Elle s'annonce par **Bonjour/AirPrint** sous le nom **DYMO LabelWriter** : macOS, iOS, Windows et Linux la trouvent. Pour l'ajouter à la main, utilisez l'adresse affichée dans les réglages, du type `ipp://192.168.1.10:631/printers/DYMO`. Les ordinateurs choisissent parmi vos formats favoris.

Le module utilise pour cela le réseau de l'hôte. Sa page web ne répond qu'à travers Home Assistant, qui lui attribue un port libre : les autres ordinateurs ne peuvent pas l'ouvrir.

Si le port **631** est déjà pris, par exemple par un autre serveur CUPS, changez **Shared printer port** dans l'onglet **Configuration** et redémarrez le module. Les ordinateurs où vous avez ajouté l'imprimante à la main ont besoin de la nouvelle adresse.

## Configuration

Presque tout se règle à l'écran, dans **Printer settings**. L'onglet **Configuration** du module contient :

| Option | Description |
|---|---|
| **Printer connection** (`backend`) | `direct` : le périphérique USB ci-dessous. `network` : un serveur d'impression DYMO. `cups` : une file CUPS. |
| **USB device** (`device`) | En général `/dev/usb/lp0`. Seulement en connexion directe. |
| **Network printer address** (`printer_host`) | IP de la DYMO, p. ex. `192.168.1.50`. Seulement en connexion réseau. |
| **Network printer port** (`printer_port`) | Port brut, **9100** pour un DYMO LabelWriter Print Server. |
| **CUPS printer name** (`cups_printer`) | Pour la connexion `cups` ou le recours à CUPS. |
| **Fall back to CUPS** (`fallback_cups`) | Essaie CUPS si l'impression USB échoue. |
| **Shared printer port** (`share_port`) | Port où impriment les autres ordinateurs quand vous partagez la DYMO USB. **631** par défaut. Redémarrez après modification. |
| **MQTT broker, port, username, password** | Votre broker, pour les boutons. Laissez vide pour utiliser Mosquitto. |

## Dépannage

- **« USB printer device does not exist » :** vérifiez que l'imprimante est allumée et branchée, puis redémarrez le module. C'est en général `/dev/usb/lp0` ; une deuxième imprimante USB peut être `/dev/usb/lp1`.
- **« Could not reach the network printer… » :** vérifiez l'IP et le port (9100), que le serveur est allumé et sur le même réseau, et qu'aucun pare-feu ou VLAN ne le bloque.
- **Étiquettes trop hautes, trop basses ou décalées :** réglez une correction pour ce format.
- **Pas de boutons dans Home Assistant :** regardez la carte **Templates**. Sans connexion MQTT, vérifiez les options MQTT et le journal du module.
- **« port 631 cannot be used » :** un autre programme l'utilise. Changez **Shared printer port** dans **Configuration** et redémarrez.
- **Les ordinateurs ne trouvent pas l'imprimante partagée :** regardez son état dans **Printer settings → Network printer**. Bonjour ne fonctionne que dans un même réseau (VLAN) ; sinon, ajoutez-la par son adresse.

## Assistance

Signalez problèmes et idées sur [GitHub](https://github.com/DIAZGZA/ha-label-studio-dymo/issues).
