#!/usr/bin/env python3
# ABOUTME: Image generation script for how-do-you-build-a-website article
# ABOUTME: Uses Ideogram API with style references for paper cutout aesthetic

import random
import sys
import importlib.util
from pathlib import Path

# Load ideogram_api module using absolute path
# Current file is in: .../Pipeline/ContentQueue/IN_PROGRESS/how-do-you-build-a-website/generate_image.py
# Parent: how-do-you-build-a-website/ -> IN_PROGRESS/ -> ContentQueue/ -> Pipeline/ -> Project Root
# So need to go up 5 levels (parent 4 times, then one more)
script_path = Path(__file__).resolve()
project_root = script_path.parent.parent.parent.parent.parent  # 5 levels up
ideogram_path = project_root / "Operations" / "ImageGeneration" / "Tools" / "ideogram_api.py"

if not ideogram_path.exists():
    print(f"ERROR: ideogram_api.py not found at {ideogram_path}")
    print(f"Script path: {script_path}")
    print(f"Project root resolved to: {project_root}")
    sys.exit(1)

spec = importlib.util.spec_from_file_location("ideogram_api", ideogram_path)
ideogram_api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ideogram_api)
generate_image = ideogram_api.generate_image

# Configuration
SLUG = "how-do-you-build-a-website"
STYLE_REF_DIR = project_root / "Operations" / "ImageGeneration" / "StyleReferences"
STYLE_SUFFIX = ", paper cutout illustration with layered depth"
NEGATIVE_PROMPT = "felt, fabric, wool, stone, moss, wood, cork, realistic textures, photographic, drawing, line art, sketch"

# Visual concept
concept = "A house being constructed from modular paper blocks, some blocks floating upward into place, with a bright doorway glowing at the entrance"

# Build full prompt
prompt = concept + STYLE_SUFFIX

# Select 5 random style references
all_refs = list(STYLE_REF_DIR.glob("*.jpg"))
print(f"Found {len(all_refs)} style reference images")

if len(all_refs) < 5:
    print(f"ERROR: Need at least 5 style references, found {len(all_refs)}")
    sys.exit(1)

selected_refs = random.sample(all_refs, 5)
print(f"\nSelected style references:")
for ref in selected_refs:
    print(f"  - {ref.name}")

print(f"\nPrompt: {prompt}")
print(f"\nGenerating image...")

# Generate image
result = generate_image(
    prompt=prompt,
    model="V3_QUALITY",
    magic_prompt="OFF",
    style_reference_images=[str(r) for r in selected_refs],
    negative_prompt=NEGATIVE_PROMPT,
    output_filename=f"{SLUG}_featured",
)

if result["success"]:
    print(f"\n✅ SUCCESS")
    print(f"Image saved to: {result['image_path']}")
    print(f"Seed: {result['seed']}")
else:
    print(f"\n❌ FAILED")
    print(f"Error: {result['error']}")
    sys.exit(1)
