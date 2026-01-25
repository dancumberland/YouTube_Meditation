# Agent 09: Featured Image Generation

## Purpose

Generate a distinctive featured image for the article using Ideogram. This agent interprets article content into abstract visual concepts and produces paper cutout illustrations using style references from existing blog images.

---

## Input Requirements

From Agent 08 (Finalization):
- Final article text (full content)
- Article title
- Primary keyword
- Meta description

---

## Process

### Step 1: Content Interpretation

Analyze the article through these interpretation steps:

1. **Core Theme**: Identify the central message or insight
2. **Visual Metaphors**: Transform the theme into 2-3 abstract visual concepts
3. **Motion/Flow**: Define a primary directional movement that represents the theme
4. **Dualities**: Identify key opposing elements or tensions in the message
5. **Form Representation**: Consider how concepts could be represented through:
   - Interweaving forms
   - Contrasting textures
   - Geometric vs organic shapes
   - Dynamic negative space
   - Symbolic color relationships

### Step 2: Concept Selection

Select a single, concrete visual concept that:
- Captures the article's essence metaphorically
- Is visually distinctive and memorable
- Works well as a paper cutout illustration
- Avoids generic stock photo subjects

**Good concepts**:
- Concrete objects with metaphorical meaning: compass, bridge, key, maze, lighthouse
- Animals as metaphors: owl (wisdom), fox (cleverness), bird (freedom)
- Abstract but visualizable: tangled gears, cracked foundation, winding path
- Nature metaphors: tree with roots, winding staircase, open door

**Avoid**:
- Abstract nouns: "strategy", "success", "implementation"
- Multiple objects or busy scenes
- Generic business imagery: handshakes, laptops, graphs

### Step 3: Generate Ideogram Prompt

Build the prompt using this format:

```
[VISUAL CONCEPT DESCRIPTION], paper cutout illustration with layered depth
```

**Examples**:
- "A compass surrounded by diverging paths, one path leading through a doorway into light, paper cutout illustration with layered depth"
- "A bird taking flight from an open cage toward distant mountains, paper cutout illustration with layered depth"
- "Concentric circles opening outward like an unfolding flower, paper cutout illustration with layered depth"

Keep the concept description concise (1-2 sentences). The style references handle the aesthetic.

### Step 4: Call Ideogram API

```python
import random
from pathlib import Path
from Operations.ImageGeneration.Tools.ideogram_api import generate_image

# Style references directory
STYLE_REF_DIR = Path("Operations/ImageGeneration/StyleReferences")
all_refs = list(STYLE_REF_DIR.glob("*.jpg"))

# Select 5 random style references
selected_refs = random.sample(all_refs, 5)

# Generate image
result = generate_image(
    prompt="[Your concept], paper cutout illustration with layered depth",
    model="V3_QUALITY",
    magic_prompt="OFF",
    style_reference_images=[str(r) for r in selected_refs],
    negative_prompt="felt, fabric, wool, stone, moss, wood, cork, realistic textures, photographic, drawing, line art, sketch",
    output_filename="{slug}_featured",
)
```

**Configuration Notes**:
- `V3_QUALITY`: Best quality output (use this for production)
- `magic_prompt="OFF"`: Use exact prompt without AI enhancement
- `style_reference_images`: 5 random images from StyleReferences/ directory
- `negative_prompt`: Excludes non-paper textures and drawing styles

### Step 5: MANDATORY Visual Verification ⚠️

**YOU MUST VIEW THE IMAGE before proceeding.** Do not rely on API success responses.

Use the Read tool to view the generated image file and check against:

**Forbidden Elements (automatic FAIL):**
- ❌ Hokusai "Great Wave" style imagery (cresting ocean waves)
- ❌ Literal ocean/water scenes
- ❌ Text or watermarks
- ❌ Felt, fabric, or non-paper textures
- ❌ Line art or drawn elements on main subjects

**Note on waves**: Only reject literal cresting ocean waves (Hokusai style). Gentle undulating paper layers, flowing ribbon shapes, or organic curves are acceptable and often enhance the paper cutout aesthetic.

**Required Elements (must have ALL):**
- ✅ Clear paper cutout aesthetic (visible texture, layers)
- ✅ At least one bright pop of color
- ✅ Depth through layered elements
- ✅ Clean composition with negative space
- ✅ Topic-appropriate imagery

**If ANY forbidden element is present:**
1. Regenerate with modified prompt (try different concept)
2. Use different random style references
3. Consider safer subjects: owl, bird, geometric shapes, botanical
4. Maximum 5 attempts before flagging for human review

**Only proceed to WebP conversion after visual verification PASSES.**

### Step 6: WebP Conversion

Convert the approved PNG to WebP for optimal web performance:

```bash
# Using cwebp (install via: brew install webp)
cwebp -q 85 {slug}_featured.png -o {slug}_featured.webp
```

Or in Python:
```python
from PIL import Image

img = Image.open(f"{slug}_featured.png")
img.save(f"{slug}_featured.webp", "WEBP", quality=85)
```

WebP provides ~92-94% file size reduction compared to PNG while maintaining visual quality.

---

## Output

### Image File
- Format: WebP (converted from PNG source)
- Dimensions: 16:9 aspect ratio (WordPress featured image)
- Location: `Operations/ImageGeneration/Generated/Final/{slug}_featured.webp`

### Metadata
```json
{
  "visual_concept": "[The chosen concept]",
  "interpretation_notes": "[Brief explanation of concept choice]",
  "prompt_used": "[Concept + style suffix]",
  "seed": "[Ideogram seed for reproducibility]",
  "style_refs_used": "[List of style reference filenames]",
  "source_png": "[Path to original PNG]",
  "file_path": "[Path to WebP output]",
  "file_size_reduction": "[e.g., 93% smaller]"
}
```

---

## Quality Criteria

See **Step 5: MANDATORY Visual Verification** for the complete checklist.

Key points:
- **Verify WebP conversion** completed successfully before upload
- **Only reject literal Hokusai-style waves** - flowing paper layers are acceptable
- Regenerate if image lacks paper cutout aesthetic or has non-paper textures

---

## Style References

The `StyleReferences/` directory contains ~200 successful paper cutout images from the blog. These are used as style references to ensure consistency.

**Why style references work**:
- Captures the Harriet Drewe aesthetic better than text prompts alone
- Provides variety through random selection (5 of 200+)
- Combined with negative prompt, prevents texture drift

---

## Integration

This agent runs after Agent 08 approval and before WordPress publishing.

**Trigger**: Article approved in Agent 08
**Output**: WebP featured image ready for WordPress upload

---

## Tool Reference

API wrapper: `Operations/ImageGeneration/Tools/ideogram_api.py`

Full example:
```python
import random
from pathlib import Path
from Operations.ImageGeneration.Tools.ideogram_api import generate_image

# Configuration
STYLE_REF_DIR = Path("Operations/ImageGeneration/StyleReferences")
STYLE_SUFFIX = ", paper cutout illustration with layered depth"
NEGATIVE_PROMPT = "felt, fabric, wool, stone, moss, wood, cork, realistic textures, photographic, drawing, line art, sketch"

# Select random style references
all_refs = list(STYLE_REF_DIR.glob("*.jpg"))
selected_refs = random.sample(all_refs, 5)

# Build prompt
concept = "A tree with deep roots extending new branches toward the sun"
prompt = concept + STYLE_SUFFIX

# Generate
result = generate_image(
    prompt=prompt,
    model="V3_QUALITY",
    magic_prompt="OFF",
    style_reference_images=[str(r) for r in selected_refs],
    negative_prompt=NEGATIVE_PROMPT,
    output_filename="article-slug_featured",
)

if result["success"]:
    print(f"Generated: {result['image_path']}")
    print(f"Seed: {result['seed']}")
else:
    print(f"Error: {result['error']}")
```
