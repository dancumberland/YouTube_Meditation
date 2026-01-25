# ABOUTME: Test script for comparing image generation configurations
# ABOUTME: Tests model types, style presets, color palettes, and prompt lengths

import random
from datetime import datetime
from pathlib import Path
from ideogram_api import generate_image

# Test output directory
TEST_DIR = Path(__file__).parent.parent / "Generated" / "Tests" / datetime.now().strftime("%Y%m%d_%H%M")
TEST_DIR.mkdir(parents=True, exist_ok=True)

# Standard test prompt (current long format)
LONG_PROMPT = """Create a handcrafted paper cutout illustration in Harriet Drewe's signature style.
IMPORTANT: Must feature distinct paper shapes with pronounced texture and visible fiber patterns,
layered and floating with authentic depth, like her 'Circle of Life' series.
Build 5-7 precisely hand-cut elements rising forward in gentle layers, each showing the natural
irregularities and character of real paper. Mix naturally textured papers with several pieces of
deeply dyed handmade paper for vibrant pops of color.
Main concept: a path diverging into multiple directions, representing career crossroads.
Use a BOLD and contemporary color palette. No text."""

# Short test prompt (proposed new format)
SHORT_PROMPT = """Path diverging into multiple directions, representing crossroads and choice.
Layered paper shapes floating with depth and shadow. 5-7 distinct cut elements in asymmetric arrangement.
Clean negative space. No text."""

# Alternative concept (to test subject variation)
ALT_CONCEPT_PROMPT = """Ascending spiral of untethered forms, representing liberation and growth.
Layered paper shapes floating with depth and shadow. 5-7 distinct cut elements in diagonal flow.
Clean negative space. No text."""

# Standard negative prompt
NEGATIVE_PROMPT = "compass, compass rose, rainbow gradient, wave pattern, Hokusai wave, identical wavy stripes"


def run_test(name: str, **kwargs):
    """Run a single test and save the result."""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")

    # Generate filename from test name
    filename = f"{name.replace(' ', '_').lower()}"
    kwargs["output_filename"] = str(TEST_DIR / filename)

    print(f"Parameters: {kwargs.get('model', 'V3_TURBO')}, style_preset={kwargs.get('style_preset', 'None')}")
    print(f"Color palette: {kwargs.get('color_palette', 'None')}")
    print(f"Prompt length: {len(kwargs.get('prompt', ''))} chars")

    result = generate_image(**kwargs)

    if result["success"]:
        print(f"SUCCESS: {result['image_path']}")
        print(f"Seed used: {result.get('seed', 'N/A')}")
    else:
        print(f"FAILED: {result['error']}")

    return result


def main():
    print(f"\nTest output directory: {TEST_DIR}")
    print("="*60)

    results = []

    # =========================================================================
    # TEST 1: Baseline - Current configuration (V3_TURBO, long prompt)
    # =========================================================================
    results.append(run_test(
        "1_baseline_turbo_long",
        prompt=LONG_PROMPT,
        model="V3_TURBO",
    ))

    # =========================================================================
    # TEST 2: V3_QUALITY with same long prompt
    # =========================================================================
    results.append(run_test(
        "2_quality_long",
        prompt=LONG_PROMPT,
        model="V3_QUALITY",
    ))

    # =========================================================================
    # TEST 3: V3_QUALITY with short prompt
    # =========================================================================
    results.append(run_test(
        "3_quality_short",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
    ))

    # =========================================================================
    # TEST 4: SURREAL_COLLAGE preset with short prompt
    # =========================================================================
    results.append(run_test(
        "4_surreal_collage_preset",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="SURREAL_COLLAGE",
    ))

    # =========================================================================
    # TEST 5: COLLAGE preset with short prompt
    # =========================================================================
    results.append(run_test(
        "5_collage_preset",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="COLLAGE",
    ))

    # =========================================================================
    # TEST 6: MIXED_MEDIA preset with short prompt
    # =========================================================================
    results.append(run_test(
        "6_mixed_media_preset",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="MIXED_MEDIA",
    ))

    # =========================================================================
    # TEST 7: SURREAL_COLLAGE with EMBER color palette (warm)
    # =========================================================================
    results.append(run_test(
        "7_surreal_ember",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="SURREAL_COLLAGE",
        color_palette={"name": "EMBER"},
    ))

    # =========================================================================
    # TEST 8: SURREAL_COLLAGE with FRESH color palette (cool)
    # =========================================================================
    results.append(run_test(
        "8_surreal_fresh",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="SURREAL_COLLAGE",
        color_palette={"name": "FRESH"},
    ))

    # =========================================================================
    # TEST 9: SURREAL_COLLAGE with JUNGLE color palette (earth)
    # =========================================================================
    results.append(run_test(
        "9_surreal_jungle",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="SURREAL_COLLAGE",
        color_palette={"name": "JUNGLE"},
    ))

    # =========================================================================
    # TEST 10: SURREAL_COLLAGE with negative prompt
    # =========================================================================
    results.append(run_test(
        "10_surreal_negative",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="SURREAL_COLLAGE",
        negative_prompt=NEGATIVE_PROMPT,
    ))

    # =========================================================================
    # TEST 11: Different concept with same configuration
    # =========================================================================
    results.append(run_test(
        "11_alt_concept",
        prompt=ALT_CONCEPT_PROMPT,
        model="V3_QUALITY",
        style_preset="SURREAL_COLLAGE",
        negative_prompt=NEGATIVE_PROMPT,
    ))

    # =========================================================================
    # TEST 12: Full configuration with explicit seed
    # =========================================================================
    results.append(run_test(
        "12_full_config_seed1",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="SURREAL_COLLAGE",
        color_palette={"name": "MAGIC"},
        negative_prompt=NEGATIVE_PROMPT,
        seed=12345,
    ))

    # =========================================================================
    # TEST 13: Same as 12 but different seed
    # =========================================================================
    results.append(run_test(
        "13_full_config_seed2",
        prompt=SHORT_PROMPT,
        model="V3_QUALITY",
        style_preset="SURREAL_COLLAGE",
        color_palette={"name": "MAGIC"},
        negative_prompt=NEGATIVE_PROMPT,
        seed=67890,
    ))

    # =========================================================================
    # Summary
    # =========================================================================
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)

    successful = sum(1 for r in results if r["success"])
    print(f"Successful: {successful}/{len(results)}")
    print(f"\nOutput directory: {TEST_DIR}")
    print("\nPlease review the generated images to compare:")
    print("  1-2: Model comparison (TURBO vs QUALITY)")
    print("  2-3: Prompt length comparison (long vs short)")
    print("  4-6: Style preset comparison (SURREAL_COLLAGE vs COLLAGE vs MIXED_MEDIA)")
    print("  7-9: Color palette comparison (EMBER vs FRESH vs JUNGLE)")
    print("  10: Effect of negative prompt")
    print("  11: Different concept same config")
    print("  12-13: Seed variation effect")


if __name__ == "__main__":
    main()
