import aiohttp
import asyncio
import json
from datetime import datetime
from config import MANIFEST_DIR
from image.prompts.gen import build_prompt
from image.open_ai.image_gen import generate_image_async

async def generate_carousel_post(post_id: int):
    """Generate 3 images + caption for an Instagram carousel post."""
    async with aiohttp.ClientSession() as session:
        prompts = [build_prompt() for _ in range(3)]
        filenames = [f"post_{post_id}_img_{i+1}.png" for i in range(3)]

        # Fire off image requests concurrently
        tasks = [generate_image_async(session, prompts[i], filenames[i]) for i in range(3)]
        image_paths = await asyncio.gather(*tasks)

        # Caption = summarize settings + subjects from prompts
        caption = (
            f"Resort Realism {post_id}: "
            f"{' | '.join([p.split('.')[0] for p in prompts])}"
        )

        manifest = {
            "post_id": post_id,
            "timestamp": datetime.utcnow().isoformat(),
            "caption": caption,
            "images": image_paths,
            "prompts": prompts
        }

        manifest_path = MANIFEST_DIR / f"post_{post_id}_manifest.json"
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)

        return manifest
