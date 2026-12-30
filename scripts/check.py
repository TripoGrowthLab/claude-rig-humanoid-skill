"""Read a skinned, animated GLB in a fresh Blender process. No cloud calls."""
from pathlib import Path
import argparse
import json
import math
import sys

import bpy
import numpy as np


ROOT = Path(__file__).resolve().parents[1]


def bind(path):
    if not bpy.app.background or bpy.data.filepath:
        raise ValueError("Use a new background process with --factory-startup")
    if path.suffix.lower() != ".glb" or not path.is_file():
        raise ValueError("Expected one trusted .glb")
    scene = bpy.context.scene
    scene.render.fps = 30
    scene.render.fps_base = 1
    previous = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path.resolve()),import_pack_images=True,merge_vertices=False)
    imported = [o for o in bpy.data.objects if o not in previous]
    arms = [o for o in imported if o.type == "ARMATURE"]
    if len(arms) != 1:
        raise ValueError("Expected exactly one armature. Check the rig export.")
    arm = arms[0]
    meshes = [o for o in imported if o.type == "MESH" and any(
        m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    if len(meshes) != 1:
        raise ValueError("Expected one mesh bound to the armature")
    if not arm.animation_data or not arm.animation_data.action:
        raise ValueError("Missing motion. Export the rig with the animation task selected.")
    action = arm.animation_data.action
    first,last = [round(x) for x in action.frame_range]
    if last<=first:
        raise ValueError("Missing motion interval")
    scene.frame_set(first)
    bones = {p.name.split(':')[-1]: p for p in arm.pose.bones}
    if len(bones) != len(arm.pose.bones):
        raise ValueError("Ambiguous bone names")
    return scene,arm,meshes[0],bones,first,last


def world_vertices(obj):
    active = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    co = np.empty(len(active.data.vertices)*3,dtype=np.float32)
    active.data.vertices.foreach_get("co",co)
    xf = np.asarray(active.matrix_world)
    return co.reshape(-1,3) @ xf[:3,:3].T + xf[:3,3]


def series(arm, bone):
    return np.asarray(arm.matrix_world @ bone.head)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--file",type=Path,default=ROOT/"examples/motion.glb")
    cli.add_argument("--control",action="store_true")
    cli.add_argument("--out",type=Path)
    opts = cli.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    scene,arm,mesh,bones,first,last = bind(opts.file)
    mesh.data.calc_loop_triangles()
    report = audit(scene,arm,mesh,bones,first,last,opts.control)
    report.update(control=opts.control, bones=len(bones), vertices=len(mesh.data.vertices),
                  triangles=len(mesh.data.loop_triangles),first_frame=first,last_frame=last,
                  clip_seconds=(last-first)/30, fps=30, frames=last-first+1)
    if opts.out:
        with opts.out.open("x",encoding="utf-8") as f:
            json.dump(report,f,allow_nan=False,indent=2)
            f.write("\n")
    print("RESULT",json.dumps({k:v for k,v in report.items()if k not in ("samples", "bone_map")},allow_nan=False))
    if not report["ok"]:
        raise RuntimeError("Rig review required. A deliberate --control is expected to fail.")



def audit(scene, arm, mesh, bones, first, last, control):
    core = ["Hips","Spine","Spine1","Neck","Head"]
    for side in ("Left","Right"):
        core += [side + part for part in ("Shoulder","Arm","ForeArm","Hand","UpLeg","Leg","Foot","ToeBase")]
    missing = sorted(set(core)-set(bones))
    if missing:
        return {"ok":False, "missing":missing}
    if control:
        # In-memory only. Remove every weight from one previously skinned vertex.
        for group in mesh.vertex_groups:
            group.remove([0])
        bpy.context.view_layer.update()
    indices = {g.index:g.name for g in mesh.vertex_groups if g.name in arm.data.bones}
    vertices = mesh.data.vertices
    counts, sums, stale, invalid = [], [], set(), 0
    for vertex in vertices:
        weights = []
        for group in vertex.groups:
            if not math.isfinite(group.weight) or not 0 <= group.weight <= 1:
                invalid += 1
            elif group.weight>1e-6:
                if group.group in indices:
                    weights.append(group.weight)
                else:
                    stale.add(mesh.vertex_groups[group.group].name)
        counts.append(len(weights))
        sums.append(sum(weights))
    unweighted = counts.count(0)
    bad_sums = sum(abs(s-1) > .001 for s in sums)
    # Skeleton-space plausibility tests for the supplied Mixamo-style biped.
    chain_errors = []
    def ancestor(child, base):
        if bones[base] not in bones[child].parent_recursive:
            chain_errors.append([base,child])
    ancestor("Head","Hips")
    for side in ("Left","Right"):
        for pair in (("Hand","ForeArm"),("ForeArm","Arm"),("Foot","Leg"),("Leg","UpLeg"),("ToeBase","Foot")):
            ancestor(side+pair[0],side+pair[1])
    coords = world_vertices(mesh)
    height = float(np.ptp(coords[:,2]))
    if height <= 1e-8:
        raise ValueError("No vertical extent")
    def H(joint):
        return float(series(arm,bones[joint])[2])
    stacked = all(H("Head")>H("Hips")>H(s+"Leg")>H(s+"Foot") for s in ("Left","Right"))
    origin = series(arm,bones["Hips"])
    samples, shifts = [],[]
    for frame in range(first,last+1):
        scene.frame_set(frame)
        root = series(arm,bones["Hips"])
        stride = (series(arm,bones["LeftFoot"])-series(arm,bones["RightFoot"]))[0]
        if frame in (first, (first+last)//2, last) or (frame-first)%10==0:
            pose = world_vertices(mesh)
            diff = pose-coords-(root-origin)
            shifts.append(float(np.linalg.norm(diff,axis=1).mean()/height))
        samples.append({"frame":frame, "hip_x":round(float(root[0]-origin[0]),6),
                        "left_minus_right_foot_x":round(float(stride),6)})
    strides = [v["left_minus_right_foot_x"]for v in samples]
    alternate = bool(min(strides)<-.05*height and max(strides)>.05*height)
    deformation = max(shifts)
    return {"ok": bool(not (missing or stale or invalid or chain_errors or unweighted or bad_sums)
                and max(counts)<=4 and stacked and alternate and deformation>.01),
            "check":"mixamo-walk", "bone_map":{k:bones[k].name for k in core},
            "required_bones":len(core),"missing":missing,"hierarchy_errors":chain_errors,
            "unused_weight_targets":sorted(stale),"bad_weights":invalid,
            "unweighted":unweighted,"weight_sums_outside_tolerance":bad_sums,
            "max_influences":max(counts), "joints_ordered_at_start":bool(stacked),
            "feet_alternate":alternate,"height":height, "hip_travel_x":samples[-1]["hip_x"],
            "max_sampled_mean_deformation_fraction":deformation,"samples":samples}



if __name__ == "__main__":
    main()
