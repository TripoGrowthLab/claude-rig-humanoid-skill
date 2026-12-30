# Usa Claude Code per creare lo scheletro e verificare la camminata

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Claude Code può coordinare un servizio di rigging collegato. Qui Tripo Studio MCP ha aggiunto scheletro e camminata all’esploratore tramite Codex. Blender controlla i pesi e i passi.

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## Eseguire l’esempio in locale

Esegui i comandi separatamente dalla radice con Blender 5.2.2. Il primo verifica l’esempio. Il secondo simula un guasto in memoria e deve dare errore.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Cosa controllare

65 ossa, 16.507 vertici con pesi e passi alternati. Rimuovere i pesi da un vertice deve causare un errore. Osserva gomiti e ginocchia.

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[Risultati delle misurazioni](docs/results.md) · [Procedura e risoluzione dei problemi](docs/workflow.md) · [Istruzioni per l’agente](SKILL.md)

## Creare un modello

Dopo aver installato le dipendenze, l’esempio funziona offline. Per creare un modello, usa Tripo Studio MCP con un agente compatibile. Incolla la richiesta qui sotto solo se non è ancora collegato.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Accedi dal browser e verifica gli strumenti. Conferma i dati e la stima dei crediti prima di avviare un’attività nel cloud. Non condividere credenziali nella chat.

[Tripo Studio MCP · Guida alla connessione](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [Esempio generato con IA](NOTICE.md) · [JSON](docs/run.json)
