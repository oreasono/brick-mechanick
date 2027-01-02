# Brick Mechanick

**Concevez des machines en briques qui bougent vraiment. Puis faites-les fabriquer.**

[brickmechanick.com](https://brickmechanick.com)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · Français · [Español](README.es.md)

Brick Mechanick est un skill open source pour agents IA. Décrivez une machine ou envoyez une photo. Votre agent la conçoit avec de vraies pièces compatibles LEGO® Technic, ajoute au besoin des pièces sur mesure imprimées en 3D, lui fait parcourir tout son mouvement pour repérer les collisions, puis réalise la notice, les images et la vidéo. Si le résultat vous plaît, vous pouvez la commander directement chez [UniMake](https://studio.unimake.ai), ou passer par un fournisseur de briques local en qui vous avez confiance. Le projet prend en charge la conception et la commande, pour les briques comme pour les pièces imprimées en 3D compatibles.

La conception et les vérifications se font sur votre ordinateur, sans compte ni service cloud.

![Un vélo à pignon fixe : la manivelle entraîne la roue arrière](docs/fixie.webp)

*Vélo à pignon fixe, 106 pièces. Un tour de manivelle fait faire un tour et demi à la roue arrière, en avant comme en arrière.*

## Essayer

Envoyez ceci à votre agent :

```text
Utilise https://github.com/oreasono/brick-mechanick pour concevoir un pont-levis à manivelle.
```

**Compatible avec** &nbsp; <a href="https://claude.ai"><img src="docs/agents/claude.svg" height="22" alt=""> Claude</a> &nbsp;&nbsp;&nbsp; <a href="https://chatgpt.com"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/agents/chatgpt-dark.svg"><img src="docs/agents/chatgpt.svg" height="22" alt=""></picture> ChatGPT</a> &nbsp;&nbsp;&nbsp; <a href="https://claude.com/claude-code"><img src="docs/agents/claude-code.svg" height="22" alt=""> Claude Code</a> &nbsp;&nbsp;&nbsp; <a href="https://github.com/openai/codex"><img src="docs/agents/codex.svg" height="22" alt=""> Codex</a>

Autres idées de demandes :

- Montre-moi comment fonctionne le vélo à pignon fixe.
- Voici une photo de ma pelleteuse. Fais-en une version avec un bras mobile.
- Ajoute un moteur et une télécommande à ce modèle.
- Fais la notice en japonais et en allemand.
- Vérifie si ce modèle peut être commandé.

## De l'idée à la machine terminée

1. **Concevoir** : L'agent étudie des références, choisit les pièces, conçoit celles à imprimer en 3D et construit le modèle
2. **Vérifier** : L'assemblage, le mouvement et les collisions sont contrôlés
3. **Motoriser** (modèles motorisés seulement) : L'agent calcule la course de chaque élément et trouve le moteur qui convient, puis ajoute et contrôle le câblage et le programme
4. **Présenter** : La notice, les images et la vidéo sont réalisées
5. **Commander** (facultatif) : Chaque pièce et chaque couleur est comparée au catalogue de l'usine UniMake, et les pièces imprimées en 3D rejoignent la même commande. Vous confirmez et payez chez UniMake
6. **Construire** : Quelqu'un l'assemble avec de vraies pièces et partage des photos

Les machines à manivelle sautent l'étape de motorisation. La liste utilise des références standard : vous trouverez aussi les briques dans n'importe quelle boutique.

## Des mécanismes prêts à l'emploi

Inutile de partir de zéro. La bibliothèque contient 31 mécanismes que votre agent peut intégrer tels quels, ou démonter et modifier. Chacun est fourni avec un modèle modifiable, son mouvement, l'endroit où l'entraîner et sa course, ses points de fixation et la liste des pièces.

| <a href="library/flat-six-engine/README.md"><img src="library/flat-six-engine/preview.webp" width="260" alt="Moteur six cylindres à plat"></a><br>Moteur six cylindres à plat | <a href="library/pantograph/README.md"><img src="library/pantograph/preview.webp" width="260" alt="Pantographe repliable"></a><br>Pantographe repliable | <a href="library/walking-leg/README.md"><img src="library/walking-leg/preview.webp" width="260" alt="Jambe marcheuse"></a><br>Jambe marcheuse |
|:---:|:---:|:---:|
| <a href="library/gripper/README.md"><img src="library/gripper/preview.webp" width="260" alt="Pince à deux doigts"></a><br>Pince à deux doigts | <a href="library/motor-steering/README.md"><img src="library/motor-steering/preview.webp" width="260" alt="Direction motorisée"></a><br>Direction motorisée | <a href="library/crawler-track/README.md"><img src="library/crawler-track/preview.webp" width="260" alt="Chenille"></a><br>Chenille |

**[Voir les 31 mécanismes (en anglais)](library/README.md)**

Moteurs et transmissions, levage et bras, portes et ponts, roues et jambes, pinces et têtes de travail, rotors. La bibliothèque continue de s'agrandir.

Essayez : « Installe le six cylindres à plat dans cette voiture et relie-le aux roues arrière. »

## Exemples de conception

Deux machines complètes à ouvrir, à modifier ou dont reprendre les mécanismes. Chacune indique où elle en est : vérifiée, motorisée, commandée, construite.

| <a href="examples/fixie/README.md"><img src="examples/fixie/images/cover.webp" width="390" alt="Vélo à pignon fixe, 106 pièces, à la main"></a><br>Vélo à pignon fixe, 106 pièces, à la main | <a href="examples/cybertruck-rc/README.md"><img src="examples/cybertruck-rc/preview.webp" width="390" alt="Cybertruck télécommandé, 1 787 pièces, trois moteurs"></a><br>Cybertruck télécommandé, 1 787 pièces, trois moteurs |
|:---:|:---:|

**[Ouvrir les exemples (en anglais)](examples/README.md)**

## Moteurs et électronique

Dites à votre agent ce qui doit bouger. Il compare le mouvement aux moteurs de la bibliothèque électronique, indique ceux qui conviennent et explique pourquoi les autres ne vont pas. Elle couvre LEGO Powered Up et d'autres moteurs qui se fixent directement aux briques, ainsi que CyberBrick, qui se loge dans des supports imprimés en 3D, avec les boutiques où les acheter. Les briques d'abord : on n'imprime que ce qu'elles ne peuvent pas faire.

**[Voir les moteurs et les hubs (en anglais)](electronics/README.md)**

Par exemple : « Ouvre et ferme la pince avec un moteur. »

## Ce que contient le skill

**Conception**

| Outil | Ce qu'il fait |
|---|---|
| Comparaison au modèle réel | Compare le modèle à des photos et des plans vus sous le même angle |
| Économie de pièces | Repère les endroits où des pièces plus grandes et moins nombreuses suffiraient |
| Choix de fabrication | Prévoit une version avec pièces imprimées en 3D, une version sans, ou les deux |
| Choix du moteur | Trouve les moteurs capables du mouvement, et donne la raison quand un moteur ne convient pas |
| Pièces imprimées en 3D | Conçoit des pièces sur mesure adaptées aux briques et les enregistre en STL |

**Vérifications**

| Outil | Ce qu'il fait |
|---|---|
| Assemblage | Repère les chevauchements, les pièces détachées et les pins ou axes mal insérés |
| Mouvement | Suit les engrenages, les articulations et les biellettes sur toute leur course |
| Collisions | Cherche les pièces qui se pénètrent à chaque position du mouvement |
| Électricité | Contrôle l'alimentation, les ports, le câblage et les charges déclarées |
| Programme | Contrôle le code Pybricks pour votre hub, ainsi que les réglages et programmes CyberBrick, sans rien connecter |
| Conduite | Compare les commandes de la télécommande au mouvement des roues et du véhicule |
| Commande | Compare chaque pièce et chaque couleur au catalogue de l'usine UniMake |

**À montrer et à partager**

| Outil | Ce qu'il produit |
|---|---|
| Notices | Des instructions de montage pas à pas en plusieurs langues, avec les pièces de chaque étape |
| Vidéo | Les mécanismes un par un, la machine entière en mouvement et des clips montés |
| Images | Des images de couverture, des vues de tous les côtés, des gros plans et des vues en transparence |
| Rendu haute qualité | Images et vidéos en lancer de rayons avec Mitsuba 3. Utilise Metal sur Mac, CUDA sur une carte NVIDIA, et le processeur ailleurs |
| Visionneuse | Une page hors ligne où vous actionnez vous-même le mécanisme |
| Modèle et liste de pièces | Un fichier LDraw modifiable (`.mpd`) et une liste avec références et couleurs |

## Remerciements

**Projets open source**

| Projet | Son rôle ici | Licence |
|---|---|---|
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | Contrôle l'assemblage | AGPL-3.0, documentation CC BY-SA 4.0 |
| [ldraw-mecha](https://github.com/anteloc/ldraw-mecha) | Décrit les mécanismes et leurs mouvements | AGPL-3.0, documentation CC BY-SA 4.0 |
| [ldraw-mujoco](https://github.com/anteloc/ldraw-mujoco) | Contrôle les collisions et la physique | AGPL-3.0 |
| [ldraw-xray](https://github.com/anteloc/ldraw-xray) | Montre l'intérieur des assemblages | AGPL-3.0 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | Moteur physique | Apache-2.0 |
| [LDraw Parts Library](https://library.ldraw.org/) | Forme des pièces | CC BY 2.0 et CC BY 4.0 |
| LDCad shadow library | Points de connexion des pièces | CC BY-SA 4.0 |
| [pybricks](https://pypi.org/project/pybricks/) et [pybricksdev](https://github.com/pybricks/pybricksdev) | Contrôlent et compilent les programmes du hub | MIT |
| [three.js](https://github.com/mrdoob/three.js) | Visionneuse de mouvement | MIT |
| [Playwright](https://github.com/microsoft/playwright) | Capture les images et les vidéos depuis le navigateur | Apache-2.0 |
| [FFmpeg](https://ffmpeg.org/) | Encode les vidéos | LGPL-2.1, certaines parties GPL-2.0 |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) | Images et vidéos en lancer de rayons | BSD-3-Clause |
| [LobeHub Icons](https://github.com/lobehub/lobe-icons) | Icônes des agents | MIT |

**Produits et services commerciaux**

- [UniMake](https://studio.unimake.ai) : prise des commandes, studio 3D en ligne et catalogue de l'usine
- [Buzee](https://buzee.io) : coffrets de briques personnalisés pour les équipes, dès une boîte
- [Claude](https://claude.ai) et [ChatGPT](https://chatgpt.com), y compris [Claude Code](https://claude.com/claude-code) et [Codex](https://github.com/openai/codex) : les agents auxquels ce skill est destiné
- [LEGO Powered Up](https://www.lego.com/themes/powered-up/about) et [CyberBrick](https://eu.store.bambulab.com/collections/cyberbrick) : les moteurs et les hubs de la bibliothèque électronique
- [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page) : ouvre et modifie les modèles exportés

## Contribuer

Le plus utile, ce sont les photos et les notes de vraies constructions. Elles montrent la solidité des emboîtements, l'importance des frottements et la force d'un moteur en charge. Les mécanismes qui mettent une vérification en défaut et les pièces dont les connexions sont fausses ou absentes nous aident aussi. Les constructions ratées sont les bienvenues.

## Le nom

*Mechanick* est une ancienne graphie anglaise de « mechanic » (mécanicien). Joseph Moxon l'a employée au XVIIe siècle dans le titre de son manuel des métiers, *Mechanick Exercises*.

## Licence

Le code est sous [AGPL-3.0](LICENSE), la documentation sous [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Les mécanismes et les exemples sont de [oreasono](https://github.com/oreasono), également sous CC BY-SA 4.0.

LEGO® et TECHNIC sont des marques du Groupe LEGO, qui ne sponsorise, n'autorise ni ne soutient ce projet.
