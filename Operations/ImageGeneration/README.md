# Image Generation System

Generates featured images for blog posts using Ideogram API in Harriet Drewe's paper cutout illustration style.

## Style

**Harriet Drewe paper cutout aesthetic**:
- Handcrafted paper shapes with visible fiber texture
- 5-7 precisely cut elements layered with depth
- Mix of natural textured papers and bold hand-dyed colors
- At least one bright pop of color (red, green, yellow, orange, blue)
- Soft geometric forms and flowing organic shapes
- No text in images

## Files

```
ImageGeneration/
├── README.md              # This file
├── Tools/
│   └── ideogram_api.py    # Ideogram V3 API wrapper
└── Generated/
    └── Final/             # Output images
```

## Usage

```python
from Operations.ImageGeneration.Tools.ideogram_api import generate_image

result = generate_image(
    prompt="[Full Harriet Drewe prompt with visual concept]",
    aspect_ratio="16x9",
    style_type="DESIGN",
    model="V3_TURBO",
    magic_prompt="OFF",
    output_filename="article-slug_featured"
)
```

## Integration

See `Pipeline/Agents/09_agent_image.md` for the full workflow:
1. Agent 09 interprets article content into visual concept
2. Generates Ideogram prompt using Harriet Drewe template
3. Calls API and saves image to `Generated/Final/`

## API Key

Set in project root `.env`:
```
IDEOGRAM_API_KEY=your_key_here
```

## Cost

~$0.03-0.09 per image (Ideogram V3)
