# What changed when we removed one vertex’s weights?

**English** · [简体中文](results.zh.md)

**The character walks. Is the skinning complete?** Play the clip, then count vertices with no bone influence. The damaged sample still alternates its feet with all 65 bones present. The weight check is the part that detects the missing vertex.

1. If the skeleton moves but the mesh slides as one piece, inspect deformation after subtracting hip travel.
2. If the mesh deforms but a small area stays behind, look for unweighted vertices and weight sums outside tolerance.
3. If both pass, review elbows, knees and boots in a fixed camera. The [preview](motion.mp4) tracks the hips.

## One-vertex control

[Original](../examples/static.glb) · [Rigged walk](../examples/motion.glb) · [Blender playback](motion.mp4) · [Cloud settings](run.json)

Tripo Studio MCP created a rig and a walk. The local check used Blender 5.2.2 at 30 fps. In the negative control we copied the same GLB into a fresh process and removed every weight from vertex 0 in memory. No file was edited. A separate run on the static asset failed at the missing armature check.

| Check | Walk | One vertex unweighted |
| :--- | ---: | ---: |
| Joints found in the required set | 21/21 | 21/21 |
| Bones in the armature | 65 | 65 |
| Vertices without a bone influence | 0 | 1 |
| Weight sums outside 1 ± 0.001 | 0 | 1 |
| Maximum active influences per vertex | 4 | 4 |
| Left and right feet alternate | Yes | Yes |
| Blender exit code | 0 | 1 |

[Complete report](sample.json) · [Fault report](control.json) · [Checker](../scripts/check.py)

## Does the mesh follow the rig?

![Hip motion and alternating steps](motion.svg)

The imported mesh has 16,507 vertices and 27,910 triangles. It has one armature and a single action with 71 poses from frame 0 through 70. The first and last keys are 2.333 seconds apart. The video includes both endpoint poses. The tracking camera follows 1.585 units of hip travel along world X.

The checker evaluates foot and hip coordinates at every frame. Left foot X minus right foot X ranges from −0.384 to +0.359. We require values on both sides of zero by at least 5% of body height. This test is specific to a walk along X.

We also subtract the displacement of the hips from every sampled vertex and average the remaining motion. At the most active sampled frame that mean reached 7.77% of body height. The check requires more than 1%. It helps detect a rigid mesh sliding along with the skeleton. We sample the start, middle, end and every tenth frame for this costlier check. Regenerate the chart with `python3 scripts/chart.py` from the project root.

## When to review by hand

Look for narrowing at the elbows, a collapsing knee, joint twists, and clipping at the boots. A passing result does not certify joint orientation, tissue deformation or engine-specific retargeting. The key names follow Mixamo conventions. We did not upload the model to Mixamo.

Khronos glTF Validator 2.0.0-dev.3.10 found no errors. The animated GLB warns that the skinned mesh is below a parent and tangent generation depends on the renderer. Check normal maps and armature transforms in the target engine.
