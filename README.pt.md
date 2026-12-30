# Crie um esqueleto com o Claude Code e confira a caminhada

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

O Claude Code pode acionar um serviço de rigging conectado. No teste, o Tripo Studio MCP adicionou o esqueleto e a caminhada do explorador pelo Codex. O Blender verifica pesos e passos.

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## Executar o exemplo localmente

Execute os comandos separadamente na raiz com o Blender 5.2.2. O primeiro verifica o exemplo. O segundo simula uma falha na memória e deve retornar um erro.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## O que verificar

65 ossos, 16.507 vértices com pesos e passos alternados. Remover os pesos de um vértice deve causar erro. Observe os cotovelos e os joelhos.

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[Resultados medidos](docs/results.md) · [Etapas e solução de problemas](docs/workflow.md) · [Instruções para o agente](SKILL.md)

## Criar seu próprio modelo

Após instalar as dependências, o exemplo funciona offline. Para criar um modelo, use o Tripo Studio MCP com um agente compatível. Cole o pedido abaixo apenas se a conexão ainda não estiver configurada.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Entre pelo navegador e confira as ferramentas. Confirme os dados de entrada e a estimativa de créditos antes de iniciar uma tarefa na nuvem. Não envie credenciais pelo chat.

[Tripo Studio MCP · Guia de conexão](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [Exemplo gerado por IA](NOTICE.md) · [JSON](docs/run.json)
