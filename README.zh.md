# Claude Code 能给静态角色自动绑骨吗？用行走动作验一次

[English](README.md) · **简体中文** · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

可以让 Claude Code 调用已连接的绑定服务。这个探险家的骨骼和行走动作由 Tripo Studio MCP 生成。示例实际在 Codex 里调用，再用 Blender 检查蒙皮权重和双脚交替。

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## 先跑本地样例

在项目根目录用 Blender 5.2.2 依次执行。第一条验证样例，第二条在内存里模拟故障，预期报错。

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## 验收要点

65 根骨骼，16,507 个顶点都有权重，双脚交替迈步。移除一个顶点的权重后检查应失败。播放时留意手肘和膝盖是否塌陷。

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

镜头跟随角色移动，GLB 保留向前位移。脚本要求一张绑定网格和 Mixamo 风格的关节命名。

[实测结果与排错](docs/results.zh.md) · [操作步骤与排错](docs/workflow.md) · [智能体操作指引](SKILL.md)

## 换成自己的模型

装好依赖后可以离线运行样例。想自己生成时，在兼容的智能体中使用 Tripo Studio MCP。尚未连接时，复制下面的安装指令。

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

在浏览器里登录，先检查工具是否可用。提交云端任务前，确认输入和预计消耗的积分。不要在聊天中发送任何凭据。

[Tripo Studio MCP · 接入说明](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [AI 生成样例](NOTICE.md) · [JSON](docs/run.json)
