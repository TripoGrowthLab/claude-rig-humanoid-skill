# Claude Code 能替靜態角色自動綁骨嗎？用走路動作驗證

[English](README.md) · [简体中文](README.zh.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Claude Code 可呼叫已連線的綁定服務。範例實際在 Codex 中使用 Tripo Studio MCP 替探險家加上骨架與走路動作，再用 Blender 檢查蒙皮權重和步伐。

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## 先執行本機範例

在專案根目錄以 Blender 5.2.2 分別執行。第一條檢查範例，第二條在記憶體中模擬故障，預期會報錯。

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## 驗收重點

65 根骨骼，16,507 個頂點皆有權重，雙腳交替踏步。移除一個頂點的權重應會報錯。播放時觀察手肘和膝蓋。

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[實測結果](docs/results.md) · [操作步驟與疑難排解](docs/workflow.md) · [助理操作指引](SKILL.md)

## 換成自己的模型

安裝相依套件後即可離線執行範例。要製作自己的模型，請在相容的 AI 助理中使用 Tripo Studio MCP。尚未連線時才需貼上下方的安裝指令。

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

請在瀏覽器登入，先確認工具可用。送出雲端工作前，確認輸入內容與預估點數。請勿在對話中提供憑證。

[Tripo Studio MCP · 設定說明](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [AI 生成範例](NOTICE.md) · [JSON](docs/run.json)
