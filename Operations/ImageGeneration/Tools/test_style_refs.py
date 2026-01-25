# ABOUTME: Test script for style reference image generation
# ABOUTME: Randomly selects reference images and tests paper cutout style

import random
from datetime import datetime
from pathlib import Path
from ideogram_api import generate_image

# Directories
STYLE_REF_DIR = Path(__file__).parent.parent / "StyleReferences"
TEST_DIR = Path(__file__).parent.parent / "Generated" / "Tests" / datetime.now().strftime("%Y%m%d_%H%M_styleref")
TEST_DIR.mkdir(parents=True, exist_ok=True)

# Get all JPG reference images
all_refs = list(STYLE_REF_DIR.glob("*.jpg"))
print(f"Found {len(all_refs)} style reference images")

# Test prompts - concept + style reinforcement
STYLE_SUFFIX = ", paper cutout illustration with layered depth"

TEST_PROMPTS = [
    "A winding path through mountains" + STYLE_SUFFIX,
    "Two hands reaching toward each other" + STYLE_SUFFIX,
    "A tree with roots transforming into wings" + STYLE_SUFFIX,
    "Nested circles opening outward" + STYLE_SUFFIX,
    "A figure standing at a crossroads" + STYLE_SUFFIX,
]


def run_test(name: str, prompt: str, num_refs: int = 30):
    """Run a single test with randomly selected style references."""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")
    print(f"Prompt: {prompt}")
    print(f"Number of style references: {num_refs}")

    # Randomly select reference images
    selected_refs = random.sample(all_refs, min(num_refs, len(all_refs)))
    total_size = sum(Path(r).stat().st_size for r in selected_refs)
    print(f"Total reference size: {total_size / 1024 / 1024:.2f} MB")

    # Generate
    result = generate_image(
        prompt=prompt,
        model="V3_QUALITY",
        magic_prompt="OFF",
        style_reference_images=[str(r) for r in selected_refs],
        output_filename=str(TEST_DIR / name.replace(" ", "_").lower()),
    )

    if result["success"]:
        print(f"SUCCESS: {result['image_path']}")
        print(f"Seed: {result.get('seed', 'N/A')}")
    else:
        print(f"FAILED: {result['error']}")

    return result


def main():
    print(f"\nTest output directory: {TEST_DIR}")
    print(f"Style references directory: {STYLE_REF_DIR}")
    print("=" * 60)

    results = []

    # Test each prompt (max 10 style references allowed)
    for i, prompt in enumerate(TEST_PROMPTS, 1):
        name = f"{i}_styleref_test"
        results.append(run_test(name, prompt, num_refs=10))

    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    successful = sum(1 for r in results if r["success"])
    print(f"Successful: {successful}/{len(results)}")
    print(f"\nOutput directory: {TEST_DIR}")


if __name__ == "__main__":
    main()
