# Brick Mechanick

**Entwirf Maschinen aus Klemmbausteinen, die sich wirklich bewegen. Und lass sie anfertigen.**

[brickmechanick.com](https://brickmechanick.com)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · Deutsch · [Français](README.fr.md) · [Español](README.es.md)

Brick Mechanick ist ein Open-Source-Skill für KI-Agenten. Beschreibe eine Maschine oder zeige ein Foto. Dein Agent entwirft sie aus echten Teilen, die mit LEGO® Technic kompatibel sind, ergänzt bei Bedarf eigene Teile aus dem 3D-Drucker, spielt die ganze Bewegung durch, sucht dabei nach Kollisionen und erstellt Anleitung, Bilder und Video. Wenn dir der Entwurf gefällt, kannst du ihn direkt bei [UniMake](https://studio.unimake.ai) bestellen oder einen Steinehändler vor Ort nehmen, dem du vertraust. Das Projekt unterstützt Entwurf und Bestellung, sowohl für Steine als auch für 3D-Druckteile, die zu ihnen passen.

Entworfen und geprüft wird auf deinem eigenen Rechner, ohne Konto und ohne Cloud-Dienst.

![Ein Fixie-Fahrrad: Die Kurbel treibt das Hinterrad an](docs/fixie.webp)

*Fixie-Fahrrad, 106 Teile. Eine Kurbelumdrehung dreht das Hinterrad anderthalbmal, vorwärts wie rückwärts.*

## Ausprobieren

Schick deinem Agenten diese Nachricht:

```text
Entwirf mit https://github.com/oreasono/brick-mechanick eine Zugbrücke mit Handkurbel.
```

**Funktioniert mit** &nbsp; <a href="https://claude.ai"><img src="docs/agents/claude.svg" height="22" alt=""> Claude</a> &nbsp;&nbsp;&nbsp; <a href="https://chatgpt.com"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/agents/chatgpt-dark.svg"><img src="docs/agents/chatgpt.svg" height="22" alt=""></picture> ChatGPT</a> &nbsp;&nbsp;&nbsp; <a href="https://claude.com/claude-code"><img src="docs/agents/claude-code.svg" height="22" alt=""> Claude Code</a> &nbsp;&nbsp;&nbsp; <a href="https://github.com/openai/codex"><img src="docs/agents/codex.svg" height="22" alt=""> Codex</a>

Weitere Ideen:

- Zeig mir, wie das Fixie funktioniert.
- Hier ist ein Foto von meinem Bagger. Bau eine Version mit beweglichem Arm.
- Ergänze bei diesem Modell einen Motor und eine Fernsteuerung.
- Erstelle die Anleitung auf Japanisch und Deutsch.
- Prüfe, ob sich dieser Entwurf bestellen lässt.

## Von der Idee zur fertigen Maschine

1. **Entwerfen**: Der Agent sichtet Vorlagen, wählt Teile aus, entwirft nötige 3D-Druckteile und baut das Modell
2. **Prüfen**: Passung, Bewegung und Kollisionen werden geprüft
3. **Antreiben** (nur motorisierte Entwürfe): Der Agent ermittelt, wie weit sich jedes Teil bewegen muss und welcher Motor das kann. Dann kommen Verkabelung und Steuerprogramm dazu und werden geprüft
4. **Zeigen**: Anleitung, Bilder und Video entstehen
5. **Bestellen** (optional): Jedes Teil und jede Farbe wird mit dem Werkskatalog von UniMake abgeglichen, 3D-Druckteile kommen in dieselbe Bestellung. Du bestätigst und bezahlst bei UniMake
6. **Bauen**: Jemand baut die Maschine aus echten Teilen und teilt Fotos

Maschinen mit Handkurbel überspringen den Schritt „Antreiben“. Die Teileliste nutzt übliche Teilenummern, die Steine bekommst du also auch in jedem anderen Laden.

## Fertige Mechanismen

Du musst nicht bei null anfangen. Die Bibliothek enthält 31 Mechanismen, die dein Agent direkt in einen Entwurf einsetzen oder zerlegen und ändern kann. Zu jedem gehören ein bearbeitbares Modell, der Bewegungsablauf, wo und wie weit er angetrieben wird, die Befestigungspunkte und eine Teileliste.

| <a href="library/flat-six-engine/README.md"><img src="library/flat-six-engine/preview.webp" width="260" alt="Sechszylinder-Boxermotor"></a><br>Sechszylinder-Boxermotor | <a href="library/pantograph/README.md"><img src="library/pantograph/preview.webp" width="260" alt="Faltbarer Stromabnehmer"></a><br>Faltbarer Stromabnehmer | <a href="library/walking-leg/README.md"><img src="library/walking-leg/preview.webp" width="260" alt="Laufbein"></a><br>Laufbein |
|:---:|:---:|:---:|
| <a href="library/gripper/README.md"><img src="library/gripper/preview.webp" width="260" alt="Zweifinger-Greifer"></a><br>Zweifinger-Greifer | <a href="library/motor-steering/README.md"><img src="library/motor-steering/preview.webp" width="260" alt="Motorlenkung"></a><br>Motorlenkung | <a href="library/crawler-track/README.md"><img src="library/crawler-track/preview.webp" width="260" alt="Raupenkette"></a><br>Raupenkette |

**[Alle 31 Mechanismen ansehen (Englisch)](library/README.md)**

Motoren und Antriebe, Hebewerke und Arme, Türen und Decks, Räder und Beine, Greifer und Arbeitsköpfe, Rotoren. Die Bibliothek wächst weiter.

Zum Beispiel: „Setz den Boxermotor in dieses Auto und verbinde ihn mit den Hinterrädern.“

## Entwurfssammlung

Zwei komplette Maschinen zum Öffnen, Ändern und Weiterverwenden. Jede zeigt, wie weit sie ist: geprüft, mit Antrieb, bestellt, gebaut.

| <a href="examples/fixie/README.md"><img src="examples/fixie/images/cover.webp" width="390" alt="Fixie, 106 Teile, von Hand bewegt"></a><br>Fixie, 106 Teile, von Hand bewegt | <a href="examples/cybertruck-rc/README.md"><img src="examples/cybertruck-rc/preview.webp" width="390" alt="Ferngesteuerter Cybertruck, 1.787 Teile, drei Motoren"></a><br>Ferngesteuerter Cybertruck, 1.787 Teile, drei Motoren |
|:---:|:---:|

**[Entwurfssammlung öffnen (Englisch)](examples/README.md)**

## Motoren und Elektronik

Sag deinem Agenten, was sich bewegen soll. Er vergleicht die Bewegung mit den Motoren in der Elektronik-Bibliothek, nennt die passenden und erklärt, warum die anderen nicht gehen. Dabei sind LEGO Powered Up und andere Motoren, die direkt an die Steine passen, sowie CyberBrick, das in 3D-gedruckten Halterungen sitzt, jeweils mit Bezugsquellen. Steine haben Vorrang: Gedruckt wird nur, was mit Steinen nicht geht.

**[Motoren und Hubs ansehen (Englisch)](electronics/README.md)**

Zum Beispiel: „Öffne und schließe den Greifer mit einem Motor.“

## Was drinsteckt

**Entwurf**

| Werkzeug | Was es macht |
|---|---|
| Vorbildvergleich | Vergleicht das Modell aus demselben Blickwinkel mit Fotos und Zeichnungen |
| Teile sparen | Findet Stellen, an denen weniger und größere Teile reichen |
| Bauweise planen | Plant eine Version mit Teilen aus dem 3D-Drucker, eine ohne oder beide |
| Motorwahl | Findet Motoren, die die Bewegung schaffen, und nennt den Grund, wenn einer nicht geht |
| 3D-Druckteile | Entwirft eigene Teile, die zu den Steinen passen, und speichert sie als STL-Dateien |

**Prüfungen**

| Werkzeug | Was es macht |
|---|---|
| Aufbauprüfung | Findet Überschneidungen, lose Teile und schlecht sitzende Pins und Achsen |
| Bewegungsprüfung | Verfolgt Zahnräder, Gelenke und Gestänge über den ganzen Weg |
| Kollisionsprüfung | Sucht in jeder Position der Bewegung nach Teilen, die ineinander ragen |
| Elektrikprüfung | Prüft Stromversorgung, Anschlüsse, Verkabelung und angegebene Lasten |
| Programmprüfung | Prüft Pybricks-Code für deinen Hub sowie Einstellungen und Programme für CyberBrick, ohne etwas zu verbinden |
| Fahrprüfung | Vergleicht Befehle der Fernsteuerung mit der Bewegung von Rädern und Fahrzeug |
| Bestellprüfung | Gleicht jedes Teil und jede Farbe mit dem Werkskatalog von UniMake ab |

**Zum Zeigen und Teilen**

| Werkzeug | Was dabei entsteht |
|---|---|
| Anleitungen | Bauanleitungen Schritt für Schritt in mehreren Sprachen, mit den Teilen für jeden Schritt |
| Video | Einzelne Mechanismen in Bewegung, die ganze Maschine in Bewegung und fertige Clips |
| Bilder | Titelbilder, Ansichten von allen Seiten, Nahaufnahmen und Durchsichten |
| Hochwertiges Rendering | Bilder und Videos mit Raytracing durch Mitsuba 3. Auf dem Mac mit Metal, auf NVIDIA-Karten mit CUDA, sonst mit dem Prozessor |
| Bewegungsansicht | Eine Offline-Seite, auf der du den Mechanismus selbst drehst |
| Modell und Teileliste | Eine bearbeitbare LDraw-Datei (`.mpd`) und eine Liste mit Teilenummern und Farben |

## Besonderer Dank

**Open-Source-Projekte**

| Projekt | Aufgabe hier | Lizenz |
|---|---|---|
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | Prüft den Aufbau | AGPL-3.0, Dokumentation CC BY-SA 4.0 |
| [ldraw-mecha](https://github.com/anteloc/ldraw-mecha) | Beschreibt Mechanismen und Bewegungen | AGPL-3.0, Dokumentation CC BY-SA 4.0 |
| [ldraw-mujoco](https://github.com/anteloc/ldraw-mujoco) | Prüft Kollisionen und Physik | AGPL-3.0 |
| [ldraw-xray](https://github.com/anteloc/ldraw-xray) | Zeigt das Innere von Baugruppen | AGPL-3.0 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | Physik-Engine | Apache-2.0 |
| [LDraw Parts Library](https://library.ldraw.org/) | Formen der Teile | CC BY 2.0 und CC BY 4.0 |
| LDCad shadow library | Verbindungsstellen der Teile | CC BY-SA 4.0 |
| [pybricks](https://pypi.org/project/pybricks/) und [pybricksdev](https://github.com/pybricks/pybricksdev) | Prüfen und kompilieren Hub-Programme | MIT |
| [three.js](https://github.com/mrdoob/three.js) | Bewegungsansicht | MIT |
| [Playwright](https://github.com/microsoft/playwright) | Nimmt Bilder und Videoframes aus dem Browser auf | Apache-2.0 |
| [FFmpeg](https://ffmpeg.org/) | Kodiert Videos | LGPL-2.1, Teile GPL-2.0 |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) | Bilder und Videos mit Raytracing | BSD-3-Clause |
| [LobeHub Icons](https://github.com/lobehub/lobe-icons) | Icons der Agenten | MIT |

**Kommerzielle Produkte und Dienste**

- [UniMake](https://studio.unimake.ai): nimmt Bestellungen an, mit Online-3D-Studio und Werkskatalog
- [Buzee](https://buzee.io): individuelle Baustein-Sets für Teams, schon ab einer Box
- [Claude](https://claude.ai) und [ChatGPT](https://chatgpt.com), einschließlich [Claude Code](https://claude.com/claude-code) und [Codex](https://github.com/openai/codex): die Agenten, für die dieser Skill gedacht ist
- [LEGO Powered Up](https://www.lego.com/themes/powered-up/about) und [CyberBrick](https://eu.store.bambulab.com/collections/cyberbrick): die Motoren und Hubs in der Elektronik-Bibliothek
- [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page): öffnet und bearbeitet die exportierten Modelle

## Mitmachen

Am meisten helfen Fotos und Notizen von echten Aufbauten. Sie zeigen, wie fest Teile halten, wie groß die Reibung ist und was ein Motor unter Last schafft. Auch Mechanismen, an denen eine Prüfung scheitert, und Teile mit falschen oder fehlenden Verbindungsstellen helfen weiter. Misslungene Aufbauten sind ebenso willkommen.

## Der Name

*Mechanick* ist eine alte englische Schreibweise von „mechanic“ (Mechaniker). Joseph Moxon verwendete sie im 17. Jahrhundert für sein Handwerksbuch *Mechanick Exercises*.

## Lizenz

Der Code steht unter [AGPL-3.0](LICENSE), die Dokumentation unter [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Mechanismen und Entwürfe stammen von [oreasono](https://github.com/oreasono) und stehen ebenfalls unter CC BY-SA 4.0.

LEGO® und TECHNIC sind Marken der LEGO Gruppe, die dieses Projekt weder sponsert noch autorisiert oder unterstützt.
