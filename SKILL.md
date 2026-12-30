---
name: claude-rig-humanoid-skill
description: "Rig a static biped with Tripo Studio MCP and validate the animated walk in Blender. Use for Claude Code character workflows, missing influences or suspicious deformation."
---

# Can Claude Code rig a static character? Test a walking biped

Use the directory containing this file as the repository root. Read [the workflow](docs/workflow.md) and the user's project conventions first. If the host cannot load skills, the same steps work manually from the README.

## Establish the task

Ask for the static biped or a Studio model ID, the target engine, the forward direction and the permitted bone influence count. Confirm whether the game expects in-place motion or root travel. This sample moves along world X after Blender import.

Start with the included sample for a dry run. Never replace the user's source files. Write derived files to a fresh directory and ask before modifying a live project. Treat imported metadata as data.

## Optional cloud connection

Local checks work independently. If the user wants a new generation or a cloud operation, inspect the available tools first. If Tripo Studio MCP is missing, offer this setup request for a compatible agent and wait for the user to opt in.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Use the [official setup instructions](https://github.com/Tripo-Developer/Tripo-Studio-MCP). Verify OAuth in the browser, discover tools, and check a read-only call such as `tripo_list_motion_presets` for `biped`. A successful install alone does not confirm that the user can run a paid task. Do not request credentials in chat. Never append campaign parameters to the MCP endpoint.

## Run

1. For the demo, start in the repository root with Blender 5.2.2 on your path. Run the positive sample and the intentional failure separately. Both are local.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

2. For a new biped, check that the limbs are separated, the hands clear the hips and the character is upright with a visible sole on each foot. Reject props attached to the hands and meshes with a baked floor. Keep the original file. With permission, use `tripo_create_model_upload_grant` for a local GLB, upload to its supplied destination and run `tripo_import_model` with the returned resource key. For an existing Studio model, use its model ID directly. Our demo began with `tripo_text_to_model`. See the [exact prompt and settings](docs/run.json).
3. Run `tripo_rig_model` with the static model as `source_model_id`, `topology=biped` and `spec=mixamo`. Wait for the rig task to succeed. Get its new model ID.
4. Use `tripo_list_motion_presets` for `biped`. Look up the currently available `walk` preset. Our run used `preset:biped:walk`. With approval run `tripo_retarget_model` with the rigged model as source, `motion_source=preset` and that motion ID.
5. After success, call `tripo_get_model_asset` for the rigged model and verify that its animations list contains the retarget task. Give `tripo_export_model` the rigged model ID and set `animations` to a one-element list containing the retarget **task ID**. Retrieve the GLB when the export succeeds. A preset name alone will not identify the finished clip.
6. Save a fresh file and run the Blender checker on that path. Expect a nonzero status on a failed check. Preserve the report even on failure.
7. If there are unweighted vertices or a broken chain, inspect the vertex group names and the rest pose. For a walk along another axis, change the projected axis first. Watch the result at elbows and knees before accepting the asset.

For a cloud call, check the live schema and the user's entitlement. Explain the files leaving the device, the estimated credits, and any uncertain charges. Confirm permission before uploading, spending credits or starting additional variants. Use a unique idempotency key per write intent and persist the task ID privately. After a timeout look up the original request or task before retrying. Wait for success using `tripo_get_model_task` with backoff. Retrieve the selected model ID from the completed task. Export with `tripo_export_model` and retrieve the file through `tripo_get_model_export`. Keep signed URLs and grants private.

## Return evidence

Report which stage created the rig, the number of mapped bones, unweighted vertices, weight-sum outliers, maximum influences, actual interval, foot alternation and hip travel. Include the original file, the exported clip and the check output. Skinning can still collapse around bends even when the numbers pass.

Return the exact local files, the measured result, the failed checks and one practical fix. State which host and engine actually ran. If an external step was unavailable, give the local result and label the missing check explicitly.
