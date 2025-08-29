import os
import base64
from pathlib import Path
import aiohttp
import asyncio
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
OUTPUT_DIR = Path(os.getenv("IMAGE_OUTPUT_DIR", "./assets/images"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

API_URL = "https://api.openai.com/v1/images/generations"

async def generate_image_async(session, prompt: str, filename: str):
    """Async image generation with DALL·E."""
    payload = {
        "model": "gpt-image-1",
        "prompt": prompt,
        "size": "1024x1024"
    }
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    async with session.post(API_URL, json=payload, headers=headers) as resp:
        if resp.status != 200:
            text = await resp.text()
            raise RuntimeError(f"OpenAI API error: {resp.status} {text}")

        data = await resp.json()
        b64_image = data["data"][0]["b64_json"]
        img_bytes = base64.b64decode(b64_image)

        file_path = OUTPUT_DIR / filename
        with open(file_path, "wb") as f:
            f.write(img_bytes)

        return str(file_path.resolve())