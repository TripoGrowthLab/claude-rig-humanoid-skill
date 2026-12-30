# Mit Claude Code ein statisches Modell riggen und den Gang prüfen

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Deutsch** · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Claude Code kann einen verbundenen Rigging-Dienst aufrufen. Hier hat Tripo Studio MCP über Codex dem Entdecker ein Skelett und eine Gehbewegung gegeben. Blender prüft die Gewichte und Schritte.

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## Beispiel lokal ausführen

Führe die Befehle im Projektordner getrennt mit Blender 5.2.2 aus. Der erste prüft die Beispieldatei. Der zweite simuliert einen Fehler im Speicher und soll fehlschlagen.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Was du prüfen solltest

65 Knochen, 16.507 gewichtete Punkte und abwechselnde Schritte. Fehlen die Gewichte an einem Punkt, muss der Test scheitern. Beobachte auch Ellbogen und Knie.

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[Messwerte](docs/results.md) · [Ablauf und Fehlerbehebung](docs/workflow.md) · [Anleitung für den Agenten](SKILL.md)

## Eigenes Modell erstellen

Nach der Einrichtung läuft das Beispiel offline. Für ein eigenes Modell kannst du Tripo Studio MCP in einem kompatiblen Agenten nutzen. Kopiere die folgende Anfrage nur, wenn die Verbindung noch fehlt.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Melde dich im Browser an und prüfe die Werkzeuge. Bestätige Eingaben und geschätzte Credits vor dem Start eines Cloud-Auftrags. Teile keine Zugangsdaten im Chat.

[Tripo Studio MCP · Einrichtung](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [KI-generiertes Beispiel](NOTICE.md) · [JSON](docs/run.json)
