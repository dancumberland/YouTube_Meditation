#!/usr/bin/env python3
# ABOUTME: Featured image generation script for professional-web-design article
# ABOUTME: Generates paper cutout illustration using Ideogram API with style references

import random
import sys
from pathlib import Path
from PIL import Image

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from Operations.ImageGeneration.Tools.ideogram_api import generate_image

# Configuration
STYLE_REF_DIR = PROJECT_ROOT / "Operations/ImageGeneration/StyleReferences"
ARTICLE_FOLDER = Path(__file__).parent
SLUG = "professional-web-design"

# Style configuration
STYLE_SUFFIX = ", paper cutout illustration with layered depth"
NEGATIVE_PROMPT = "felt, fabric, wool, stone, moss, wood, cork, realistic textures, photographic, drawing, line art, sketch"

def generate_featured_image():
    """Generate featured image for professional-web-design article."""

    # Visual concept: Bridge connecting two landscapes
    # Represents the career transition and the website as connecting element
    concept = "A bridge made of geometric building blocks connecting two landscapes, one side showing construction tools and scaffolding, the other showing a polished modern structure, representing a journey of building and professional growth"

    prompt = concept + STYLE_SUFFIX

    # Select 5 random style references
    all_refs = list(STYLE_REF_DIR.glob("*.jpg"))

    if len(all_refs) < 5:
        print(f"Warning: Only {len(all_refs)} style references found. Expected 5+")
        return {"success": False, "error": "Insufficient style references"}

    selected_refs = random.sample(all_refs, 5)

    print(f"Visual Concept: {concept}")
    print(f"Full Prompt: {prompt}")
    print(f"Style References: {[r.name for r in selected_refs]}")
    print("\nGenerating image...")

    # Generate image
    result = generate_image(
        prompt=prompt,
        model="V3_QUALITY",
        magic_prompt="OFF",
        style_reference_images=[str(r) for r in selected_refs],
        negative_prompt=NEGATIVE_PROMPT,
        output_filename=f"{SLUG}_featured",
    )

    if not result["success"]:
        print(f"Error: {result['error']}")
        return result

    print(f"\n✓ Image generated successfully")
    print(f"  Path: {result['image_path']}")
    print(f"  Seed: {result['seed']}")

    # Convert to WebP
    print("\nConverting to WebP...")
    png_path = Path(result['image_path'])
    webp_path = png_path.with_suffix('.webp')

    try:
        img = Image.open(png_path)
        img.save(webp_path, "WEBP", quality=85)

        # Calculate file size reduction
        png_size = png_path.stat().st_size
        webp_size = webp_path.stat().st_size
        reduction_pct = round((1 - webp_size / png_size) * 100)

        print(f"✓ WebP conversion complete")
        print(f"  WebP Path: {webp_path}")
        print(f"  File size reduction: {reduction_pct}%")

        result['webp_path'] = str(webp_path)
        result['file_size_reduction'] = f"{reduction_pct}%"
        result['visual_concept'] = concept
        result['style_refs_used'] = [r.name for r in selected_refs]

    except Exception as e:
        print(f"Warning: WebP conversion failed: {e}")
        result['webp_conversion_error'] = str(e)

    return result

if __name__ == "__main__":
    result = generate_featured_image()

    if result["success"]:
        print("\n" + "="*60)
        print("IMAGE GENERATION COMPLETE")
        print("="*60)
        print(f"PNG: {result['image_path']}")
        if 'webp_path' in result:
            print(f"WebP: {result['webp_path']}")
        print(f"Seed: {result['seed']}")
        print("\n⚠️  NEXT STEP: Manually verify image meets quality criteria")
        print("    - Paper cutout aesthetic")
        print("    - No Hokusai waves")
        print("    - No text/watermarks")
        print("    - Topic-appropriate imagery")
        sys.exit(0)
    else:
        print(f"\n❌ FAILED: {result['error']}")
        sys.exit(1)
