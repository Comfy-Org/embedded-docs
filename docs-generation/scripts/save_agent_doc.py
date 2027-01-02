#!/usr/bin/env python3
"""Finalize an agent-written en.md body: validate, inject title/disclaimer/fingerprint, save.

Workflow (daily cron, agent-authored English):
    1. python3 scripts/scan_missing_nodes.py                 # script: which nodes changed (hash)
    2. agent reads ai_input/<Node>/{source_code.py,basic_info.json}
       plus the existing en.md, writes the NEW en.md body to a file
    3. python3 scripts/save_agent_doc.py --node <Node> --body /tmp/<Node>.md [--dry-run]
    4. python3 scripts/batch_translate_docs.py --lang <L> --node-list <Node> --force
                                                              # script: 11-language translation

The agent writes prose only (H1 omitted). This script owns every mechanical part:
title from the frontend display_name, the AI-generated disclaimer, and the
SHA-256 source fingerprint footer, so hand-written docs stay byte-compatible
with the pipeline format.

Validation before saving (fail fast, never write a broken doc):
  - body must contain "## Inputs" and "## Outputs" tables
  - every Inputs row must look like `| `name` | desc | TYPE | Yes/No | range |`
  - data types must be English schema identifiers (MODEL, IMAGE, ...)
  - no markdown code fences wrapping the document
  - exactly one H1 after title injection

Exit code 0 = saved (or dry-run OK), 1 = validation failed, nothing written.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib.doc_disclaimer import (
    compose_document,
    create_en_disclaimer,
    strip_ai_disclaimer,
)
from lib.doc_title import ensure_doc_title, strip_leading_h1
from lib.hash_footer import (
    format_source_hash_footer,
    load_node_source_sha256,
    strip_source_hash_footer,
)
from lib.paths import default_embedded_docs_path

DOCS_OUTPUT_PATH = default_embedded_docs_path() / "comfyui_embedded_docs" / "docs"

# schema identifiers that must remain English in the Data Type column
VALID_TYPES = {
    "MODEL", "MODEL_PATCH", "IMAGE", "MASK", "LATENT", "CONDITIONING", "CLIP", "VAE",
    "STRING", "INT", "FLOAT", "BOOLEAN", "COMBO", "DYNAMIC_COMBO", "AUDIO", "VIDEO",
    "BOUNDING_BOX", "FILE3D", "FILE3DGLB", "FILE3DFBX", "PROMPT", "EXTRA_PNGINFO",
    # Other single-format 3D file handles (IO.File3DOBJ / File3DSTL / File3DUSDZ),
    # e.g. the OBJ, STL and USDZ outputs of Meshy: Image to Relief.
    "FILE3DOBJ", "FILE3DSTL", "FILE3DUSDZ",
    "WEBCAM", "GUIDER", "SAMPLER", "SIGMAS", "NOISE", "ANY", "PK_HOOK", "MESH",
    "AUTO_TRIGGER", "IC_LORA_PARAMETERS", "MODEL_TASK_ID", "IMAGE_TASK_ID",
    # Optical flow model handle (io.Custom("OPTICAL_FLOW")) shared by the Optical
    # Flow model loader and the nodes that follow its motion.
    "OPTICAL_FLOW",
    # Array inputs/outputs (e.g. IO.Array.Input for Create Bounding Boxes output).
    "ARRAY",
    # Custom (IO.Custom) widget types used by partner nodes, e.g. Recraft Controls.
    "CUSTOM",
    # Repeating row groups (IO.DynamicGroup.Input -> io_type COMFY_DYNAMICGROUP_V3),
    # e.g. the loras stack in LoadLoraModel / LoadLoraTextEncoder.
    "DYNAMIC_GROUP",
    # Latent operation handles passed between the latent operation nodes
    # (e.g. the `operation` output of LatentOperationBlend).
    "LATENT_OPERATION",
    # Latent upscale model handle (IO.LatentUpscaleModel.Input), e.g. the
    # MiniMax H3 latent upscaler node.
    "LATENT_UPSCALE_MODEL",
    # Custom voice handle emitted by Fish Audio Voice Selector and consumed by
    # Fish Audio Text to Speech (IO.Custom(FISHAUDIO_VOICE)).
    "FISHAUDIO_VOICE",
    # Breeze voice handle (IO.Custom(BREEZE_VOICE)) shared by the Breeze voice
    # selector and the voice-creation nodes that feed Breeze Text to Speech.
    "BREEZE_VOICE",
    # Color picker widget (IO.Color.Input, io_type COLOR), e.g. the fill color
    # of Pad Image.
    "COLOR",
    # Growable input groups (IO.Autogrow.Input -> io_type COMFY_AUTOGROW),
    # e.g. the product_images stack in Bria Product Holding / Virtual Try-On
    # and the reference images in the Ideogram Vector nodes.
    "AUTOGROW",
    # Vector output of the Ideogram Vector nodes (IO.SVG.Output).
    "SVG",
    # Task handle emitted by the Meshy nodes (IO.Custom("MESHY_TASK_ID")) and the
    # rigged handle those nodes pass on (IO.Custom("MESHY_RIGGED_TASK_ID")).
    "MESHY_TASK_ID",
    "MESHY_RIGGED_TASK_ID",
    # Camera info handle (IO.Load3DCamera.Input, io_type LOAD3D_CAMERA),
    # e.g. the optional `camera_info` of MiniMax H3 Max Camera Control.
    "LOAD3D_CAMERA",
    # CLIP vision model handle (IO.ClipVision.Input), e.g. Direct3D-V3 Conditioning.
    "CLIP_VISION",
    # Task id handle emitted by the Rodin nodes (IO.Custom("RODIN_TASK_ID,STRING")).
    "RODIN_TASK_ID",
    # Motion clip handle emitted by Meshy: Video to Motion (IO.Custom("MESHY_MOTION_TASK_ID,STRING")).
    "MESHY_MOTION_TASK_ID",
    # Any 3D file handle (IO.File3DAny), e.g. the multi-type `model_3d` of the Rodin nodes.
    "FILE3DANY",
    # File handle emitted by OpenAI ChatGPT Input Files (IO.Custom("OPENAI_INPUT_FILES")),
    # consumed by the `files` input of the OpenAI ChatGPT nodes.
    "OPENAI_INPUT_FILES",
    # Model state handle (io.ModelState -> io_type MODEL_STATE): a writable
    # conversation state such as an LLM's KV cache, carried by Generate Text
    # and the Load / Save Model State nodes.
    "MODEL_STATE",
}

ROW_RE = re.compile(r"^\|")
FENCE_LINE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def has_outer_fence(body: str) -> bool:
    """True when a fence wraps the whole body (any info string: ```, ```md, ```markdown).

    Inner fenced blocks are legitimate body content and are allowed; only a
    wrapper around the entire body is rejected. Per CommonMark the closing fence
    must use the same marker character, be at least as long as the opener, and
    carry nothing but spaces or tabs after it.
    """
    lines = [l for l in body.splitlines() if l.strip()]
    if len(lines) < 2:
        return False
    opener = FENCE_LINE_RE.match(lines[0])
    if opener is None:
        return False
    marker = opener.group(1)
    closer = re.fullmatch(rf"[ \t]{{0,3}}{re.escape(marker[0])}{{{len(marker)},}}[ \t]*", lines[-1])
    return closer is not None


def validate(body: str, node_name: str) -> list[str]:
    """Return a list of problems; empty means the body is saveable."""
    problems: list[str] = []

    if has_outer_fence(body):
        problems.append("body is wrapped in a code fence (strip the outer fence)")

    if "## Inputs" not in body:
        problems.append("missing '## Inputs' section")
    if "## Outputs" not in body:
        problems.append("missing '## Outputs' section")

    # Inputs table: parameter rows must carry an English data type and Yes/No
    in_inputs = False
    in_outputs = False
    input_rows = output_rows = 0
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("## "):
            in_inputs = s.startswith("## Inputs")
            in_outputs = "output" in s.lower()
            continue
        if not s.startswith("|") or s.startswith("|---") or re.match(r"^\|[\s:\-|]+\|$", s):
            continue
        cells = [c.strip() for c in s.split("|")[1:-1]]
        if in_inputs:
            if cells and cells[0].lower() in ("parameter", "参数"):
                continue  # header
            input_rows += 1
            if len(cells) < 5:
                problems.append(f"inputs row has {len(cells)} cells, expected 5: {s[:80]}")
                continue
            name, _desc, dtype, required = cells[0], cells[1], cells[2], cells[3]
            if not name.startswith("`") or not name.endswith("`"):
                problems.append(f"input name not backticked: {name!r}")
            # A port may accept several schema types (IO.Custom("A,STRING")), which the
            # docs render as a comma-separated cell. Every token must be a schema name.
            bad_types = [t.strip() for t in dtype.split(",") if t.strip() not in VALID_TYPES]
            if bad_types:
                problems.append(f"input {name} has non-schema data type: {dtype!r}")
            if required not in ("Yes", "No"):
                problems.append(f"input {name} Required must be Yes/No, got {required!r}")
        elif in_outputs:
            if cells and "output name" in cells[0].lower():
                continue
            output_rows += 1
            if len(cells) < 3:
                problems.append(f"outputs row has {len(cells)} cells, expected 3: {s[:80]}")

    if input_rows == 0:
        problems.append("no input parameter rows found")
    if output_rows == 0:
        problems.append("no output rows found")

    h1s = re.findall(r"^# .+", body, re.MULTILINE)
    if h1s:
        problems.append(
            f"{len(h1s)} H1 heading(s) in body (the script injects the title; "
            f"write the body without any H1)")

    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--node", required=True, help="Node name (docs/<Node>/)")
    ap.add_argument("--body", required=True, help="Path to the agent-written markdown body")
    ap.add_argument("--dry-run", action="store_true", help="Validate and print, do not write")
    args = ap.parse_args()

    node = args.node
    body_path = Path(args.body)
    if not body_path.exists():
        print(f"❌ body file not found: {body_path}", file=sys.stderr)
        return 1
    body = strip_source_hash_footer(strip_ai_disclaimer(body_path.read_text(encoding="utf-8")))

    problems = validate(body, node)
    if problems:
        print(f"❌ validation failed for {node}:")
        for p in problems:
            print(f"   - {p}")
        return 1

    sha = load_node_source_sha256(node)
    if not sha:
        print(f"⚠️  no source hash for {node}: saving without fingerprint footer")
        footer = ""
    else:
        footer = format_source_hash_footer(sha)

    doc_dir = DOCS_OUTPUT_PATH / node
    doc_file = doc_dir / "en.md"
    # The directory has to exist before the disclaimer is built, otherwise the
    # "Edit on GitHub" link falls back to the docs tree on a node's first save.
    if not args.dry_run:
        doc_dir.mkdir(parents=True, exist_ok=True)

    final = compose_document(
        ensure_doc_title(strip_leading_h1(body), node, "en"),
        create_en_disclaimer(node),
        footer,
    )

    if args.dry_run:
        print(f"✅ {node}: validation passed ({len(final)} bytes) [dry-run, not written]")
        print("-" * 70)
        print(final)
        return 0

    doc_file.write_text(final, encoding="utf-8")
    print(f"✅ {node}: en.md saved ({len(final)} bytes, fingerprint {'yes' if footer else 'none'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
