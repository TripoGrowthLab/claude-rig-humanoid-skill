# Claude Code で静止モデルにリグを付けて歩行を確認する

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · **日本語** · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Claude Code から連携済みのリギングサービスを呼び出せます。今回は Codex から Tripo Studio MCP で探検家に骨格と歩行を追加し、Blender でウェイトと足運びを検証しました。

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## サンプルをローカルで実行

Blender 5.2.2 でプロジェクト直下から別々に実行します。最初は実例、次はメモリ上で異常を再現するため、エラー終了が正常です。

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## 確認する項目

ボーンは 65 本。全 16,507 頂点にウェイトがあり、左右の足が交互に出ます。1 頂点のウェイトを消すと検査に失敗します。肘と膝も確認してください。

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[測定結果](docs/results.md) · [手順とトラブル対処](docs/workflow.md) · [エージェント向け手順](SKILL.md)

## 新しいモデルを作る

環境を整えれば、サンプルはオフラインで動きます。自分で生成するには、対応エージェントで Tripo Studio MCP を使います。未接続の場合のみ、下の依頼文を貼り付けてください。

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

ブラウザーでログインし、利用できるツールを確認します。クラウドで実行する前に入力と消費クレジットの見積もりを確認し、認証情報はチャットに書かないでください。

[Tripo Studio MCP · 接続ガイド](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [AI 生成サンプル](NOTICE.md) · [JSON](docs/run.json)
