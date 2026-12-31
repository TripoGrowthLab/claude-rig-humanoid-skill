# 角色能走，也可能漏绑，怎样用一个顶点验证

[English](results.md) · **简体中文** · [返回项目](../README.zh.md)

**角色已经能走，为什么还要检查权重？** 给走路的人物故意去掉一个顶点的全部权重，脚步仍然交替、骨骼仍有 65 根。逐点检查才发现漏绑。

[静态模型](../examples/static.glb) · [带动作的模型](../examples/motion.glb) · [走路视频](motion.mp4)

| 检查项 | 原动作 | 故意去除一个顶点的权重 |
| --- | ---: | ---: |
| 必需关节 | 21/21 | 21/21 |
| 缺少骨骼影响的顶点 | 0 | 1 |
| 权重和超出 1 ± 0.001 的顶点 | 0 | 1 |
| 左右脚交替 | 是 | 是 |
| 退出状态 | 0 | 1 |

## 用 Blender 复核

从仓库根目录分别运行这两条命令。第二次只改内存中的顶点 0，预期检查失败。原 GLB 保持不变。

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## 动作异常时，先分清是哪一步

- 骨架前进，网格像一整块一样滑动。先扣掉髋部整体平移，再测顶点相对运动。本例在采样帧中，平均相对位移峰值为身高的 7.77%，高于 1% 门槛。
- 一小片皮肤停在原地。检查 16,507 个顶点的骨骼影响和权重和。先修漏绑，再做动作重定向。
- 想看脚是否落地。视频相机跟着人物走。换成固定机位，以每秒 30 帧播放第 0–70 帧，检查脚底、肘部、膝盖和靴子。左右脚 X 坐标差的正负变化说明这段沿 X 轴的动作有交替迈步，仍要单看脚滑。

![髋部轨迹与脚步](motion.svg)

实际云端绑定和走路动作由 Codex 连接 Tripo Studio MCP 完成。本地验证使用 Blender 5.2.2。Claude Code 的操作方式见[工作流](workflow.md)。模型使用 Mixamo 风格的骨骼命名，本次未上传到 Mixamo，也未验证特定游戏引擎里的重定向。

[正常报告](sample.json) · [反例报告](control.json) · [检查脚本](../scripts/check.py)
