# ABOUTME: Ideogram API wrapper for generating blog featured images
# ABOUTME: Supports both V2 (legacy) and V3 endpoints with quality tiers

import os
import sys
import requests
import json
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from project root
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("IDEOGRAM_API_KEY")

# API endpoints
API_URL_V2 = "https://api.ideogram.ai/generate"
API_URL_V3 = "https://api.ideogram.ai/v1/ideogram-v3/generate"

# Output directory for generated images
OUTPUT_DIR = Path(__file__).parent.parent / "Generated" / "Final"


def generate_image(
    prompt: str,
    aspect_ratio: str = "16x9",
    style_type: str = "DESIGN",
    model: str = "V3_TURBO",
    magic_prompt: str = "OFF",
    output_filename: str = None,
    seed: int = None,
    negative_prompt: str = None,
    color_palette: dict = None,
    style_preset: str = None,
    style_reference_images: list = None,
) -> dict:
    """
    Generate an image using Ideogram API.

    Args:
        prompt: The text prompt for image generation
        aspect_ratio: Image dimensions (default: 16x9 for blog featured images)
        style_type: GENERAL, REALISTIC, DESIGN, or FICTION (ignored if style_preset or style_reference used)
        model: V2, V3_TURBO (default), V3_DEFAULT, or V3_QUALITY
        magic_prompt: AUTO, ON, or OFF (OFF to use exact prompt)
        output_filename: Optional filename (without extension)
        seed: Random seed for reproducible generation (V3 only)
        negative_prompt: Description of what to exclude from image (V3 only)
        color_palette: Dict with 'name' (preset) or 'members' (custom hex colors) (V3 only)
        style_preset: One of 50+ presets like SURREAL_COLLAGE, COLLAGE, etc. (V3 only)
        style_reference_images: List of file paths to use as style references (V3 only, max 10MB total)

    Returns:
        dict with 'success', 'image_path', 'url', 'model', 'seed', and 'error' keys
    """
    if not API_KEY:
        return {"success": False, "error": "IDEOGRAM_API_KEY not found in .env"}

    # Determine which endpoint and format to use
    use_v3 = model.startswith("V3")

    if use_v3:
        # Map rendering speed from model name
        speed_map = {
            "V3_TURBO": "TURBO",
            "V3_DEFAULT": "DEFAULT",
            "V3_QUALITY": "QUALITY",
        }
        rendering_speed = speed_map.get(model, "QUALITY")

        api_url = API_URL_V3

        # Style references require multipart/form-data
        if style_reference_images:
            headers = {"Api-Key": API_KEY}

            # Build form data
            data = {
                "prompt": prompt,
                "aspect_ratio": aspect_ratio,
                "rendering_speed": rendering_speed,
                "magic_prompt_option": magic_prompt,
                "num_images": "1",
            }

            # Optional parameters
            if seed is not None:
                data["seed"] = str(seed)
            if negative_prompt:
                data["negative_prompt"] = negative_prompt
            if color_palette:
                data["color_palette"] = json.dumps(color_palette)

            # Open style reference image files
            files = []
            opened_files = []
            for img_path in style_reference_images:
                f = open(img_path, "rb")
                opened_files.append(f)
                files.append(("style_reference_images", f))

            request_kwargs = {"headers": headers, "data": data, "files": files}

        else:
            # Standard JSON request (no style references)
            headers = {
                "Api-Key": API_KEY,
                "Content-Type": "application/json",
            }

            payload = {
                "prompt": prompt,
                "aspect_ratio": aspect_ratio,
                "rendering_speed": rendering_speed,
                "magic_prompt_option": magic_prompt,
                "num_images": 1,
            }

            # style_preset and style_type are mutually exclusive
            if style_preset:
                payload["style_preset"] = style_preset
            else:
                payload["style_type"] = style_type

            # Optional V3 parameters
            if seed is not None:
                payload["seed"] = seed
            if negative_prompt:
                payload["negative_prompt"] = negative_prompt
            if color_palette:
                payload["color_palette"] = color_palette

            request_kwargs = {"headers": headers, "json": payload}
            opened_files = []

    else:
        # V2 (legacy) endpoint uses JSON
        headers = {
            "Api-Key": API_KEY,
            "Content-Type": "application/json",
        }

        # Map simple aspect ratio to V2 format
        aspect_map = {
            "16x9": "ASPECT_16_9",
            "1x1": "ASPECT_1_1",
            "9x16": "ASPECT_9_16",
            "4x3": "ASPECT_4_3",
            "3x4": "ASPECT_3_4",
        }
        ideogram_aspect = aspect_map.get(aspect_ratio, "ASPECT_16_9")

        payload = {
            "image_request": {
                "prompt": prompt,
                "aspect_ratio": ideogram_aspect,
                "style_type": style_type,
                "magic_prompt_option": magic_prompt,
                "model": "V_2",
                "num_images": 1,
            }
        }

        api_url = API_URL_V2
        request_kwargs = {"headers": headers, "json": payload}
        opened_files = []

    try:
        response = requests.post(api_url, **request_kwargs)

        # Close any opened style reference files
        for f in opened_files:
            f.close()

        response.raise_for_status()

        result = response.json()

        if not result.get("data") or len(result["data"]) == 0:
            return {"success": False, "error": "No image data in response"}

        image_data = result["data"][0]
        image_url = image_data.get("url")

        if not image_url:
            return {"success": False, "error": "No image URL in response"}

        # Download the image (URLs expire)
        image_response = requests.get(image_url)
        image_response.raise_for_status()

        # Create output directory if needed
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        # Generate filename
        if output_filename:
            filename = f"{output_filename}.png"
        else:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"featured_{timestamp}.png"

        output_path = OUTPUT_DIR / filename

        # Save the image
        with open(output_path, "wb") as f:
            f.write(image_response.content)

        return {
            "success": True,
            "image_path": str(output_path),
            "url": image_url,
            "model": model,
            "seed": image_data.get("seed"),
            "prompt_used": image_data.get("prompt", prompt),
        }

    except requests.exceptions.HTTPError as e:
        # Ensure files are closed on error
        for f in opened_files:
            try:
                f.close()
            except:
                pass
        error_detail = ""
        try:
            error_detail = e.response.json()
        except:
            error_detail = e.response.text
        return {"success": False, "error": f"HTTP {e.response.status_code}: {error_detail}"}
    except Exception as e:
        # Ensure files are closed on error
        for f in opened_files:
            try:
                f.close()
            except:
                pass
        return {"success": False, "error": str(e)}


def test_api():
    """Quick test to verify API connection."""
    test_prompt = "A simple red circle on white background, minimal, clean"
    print(f"Testing Ideogram API with prompt: {test_prompt}")
    result = generate_image(test_prompt, output_filename="test_image")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--test":
            test_api()
        else:
            # Use provided prompt
            prompt = " ".join(sys.argv[1:])
            result = generate_image(prompt)
            print(json.dumps(result, indent=2))
    else:
        print("Usage:")
        print("  python ideogram_api.py --test")
        print("  python ideogram_api.py 'Your image prompt here'")
