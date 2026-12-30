# Avec Claude Code, ajouter un squelette à un personnage et tester sa marche

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · **Français** · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Claude Code peut piloter un service de rigging connecté. Ici, Tripo Studio MCP a ajouté le squelette et la marche de l’explorateur via Codex. Blender vérifie les poids et le mouvement des pieds.

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## Lancer l’exemple en local

Lancez ces commandes séparément à la racine avec Blender 5.2.2. La première vérifie le modèle. La seconde simule une anomalie en mémoire et doit échouer.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Points à vérifier

65 os, 16 507 sommets pondérés et des pas alternés. Retirer les poids d’un sommet doit faire échouer le test. Observez les coudes et les genoux.

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[Résultats mesurés](docs/results.md) · [Procédure et dépannage](docs/workflow.md) · [Consignes pour l’agent](SKILL.md)

## Créer votre propre modèle

Une fois les outils installés, l’exemple fonctionne hors ligne. Pour créer un modèle, utilisez Tripo Studio MCP dans un agent compatible. Copiez la demande ci-dessous uniquement si la connexion manque.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Connectez-vous dans le navigateur et vérifiez les outils. Confirmez les entrées et le coût estimé en crédits avant de lancer une tâche en ligne. Ne partagez jamais vos identifiants dans la conversation.

[Tripo Studio MCP · Guide de connexion](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [Exemple généré par IA](NOTICE.md) · [JSON](docs/run.json)
