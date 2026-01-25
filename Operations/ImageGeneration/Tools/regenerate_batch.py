# ABOUTME: Batch regenerate featured images for published articles
# ABOUTME: Uses style references + negative prompt for paper cutout aesthetic

import random
import time
from pathlib import Path
from ideogram_api import generate_image

# Directories
STYLE_REF_DIR = Path(__file__).parent.parent / "StyleReferences"
CONTENT_DIR = Path(__file__).parent.parent.parent.parent / "Pipeline" / "ContentQueue" / "IN_PROGRESS"

# Get all style reference images
all_refs = list(STYLE_REF_DIR.glob("*.jpg"))
print(f"Found {len(all_refs)} style reference images")

# Configuration
STYLE_SUFFIX = ", paper cutout illustration with layered depth"
NEGATIVE_PROMPT = "felt, fabric, wool, stone, moss, wood, cork, realistic textures, photographic, drawing, line art, sketch"
NUM_REFS = 5

# Visual concepts for each article (concept only, style suffix added automatically)
ARTICLE_CONCEPTS = {
    "career-change-at-40": "A compass surrounded by diverging paths, one path leading through a doorway into light",
    "career-change-at-50": "A tree with deep roots extending new branches toward the sun",
    "career-pivot-how-to": "A bridge connecting two distinct landscapes, one structured and one organic",
    "complete-guide-changing-careers": "A map with multiple routes converging at a central destination point",
    "finding-yourself": "A mirror reflecting layered silhouettes, each slightly different",
    "identity-crisis": "A figure emerging from fragmented geometric shapes reforming into wholeness",
    "know-yourself-guide": "Concentric circles opening outward like an unfolding flower",
    "leaving-corporate-job": "A bird taking flight from an open cage toward distant mountains",
    "mid-life-career-change": "A winding staircase spiraling upward through clouds into new terrain",
    "quit-my-job-guide": "A door standing open at a crossroads with light streaming through",
}


def generate_article_image(slug: str, concept: str) -> dict:
    """Generate a featured image for an article."""
    print(f"\n{'='*60}")
    print(f"Generating image for: {slug}")
    print(f"Concept: {concept}")
    print(f"{'='*60}")

    # Select random style references
    selected_refs = random.sample(all_refs, min(NUM_REFS, len(all_refs)))
    print(f"Using {len(selected_refs)} style references")

    # Build full prompt
    prompt = concept + STYLE_SUFFIX

    # Generate (outputs to Generated/Final/{slug}_featured.png)
    result = generate_image(
        prompt=prompt,
        model="V3_QUALITY",
        magic_prompt="OFF",
        style_reference_images=[str(r) for r in selected_refs],
        negative_prompt=NEGATIVE_PROMPT,
        output_filename=f"{slug}_featured",
    )

    if result["success"]:
        print(f"SUCCESS: {result['image_path']}")
        print(f"Seed: {result.get('seed', 'N/A')}")
    else:
        print(f"FAILED: {result['error']}")

    return result


def main():
    print("Batch Image Regeneration")
    print(f"Articles to process: {len(ARTICLE_CONCEPTS)}")
    print("=" * 60)

    results = []
    for i, (slug, concept) in enumerate(ARTICLE_CONCEPTS.items()):
        if i > 0:
            print("\nWaiting 3 seconds before next request...")
            time.sleep(3)
        result = generate_article_image(slug, concept)
        result["slug"] = slug
        results.append(result)

    # Summary
    print("\n" + "=" * 60)
    print("BATCH SUMMARY")
    print("=" * 60)
    successful = [r for r in results if r["success"]]
    failed = [r for r in results if not r["success"]]

    print(f"Successful: {len(successful)}/{len(results)}")
    if failed:
        print(f"\nFailed articles:")
        for r in failed:
            print(f"  - {r['slug']}: {r['error']}")

    print("\nNext step: Convert to WebP and verify each image")


if __name__ == "__main__":
    main()
