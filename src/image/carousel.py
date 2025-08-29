import aiohttp
import asyncio
import json
from datetime import datetime
from config import MANIFEST_DIR
from prompts import build_prompt
from image.image_service import get_image_provider

async def generate_carousel_post(post_id: int):
    """
    Generate a 3-image carousel + caption + manifest for Instagram.
    Uses whichever provider is configured in .env.
    """
    provider = get_image_provider()

    async with aiohttp.ClientSession() as session:
        # Build 3 unique prompts
        prompts = [build_prompt() for _ in range(3)]
        filenames = [f"post_{post_id}_img_{i+1}.png" for i in range(3)]

        # Fire off 3 requests concurrently (respects global semaphore)
        tasks = [
            provider.generate_image(session, prompts[i], filenames[i])
            for i in range(3)
        ]
        image_paths = await asyncio.gather(*tasks)

        # Build caption from combined prompt context
        caption = (
            f"Resort Realism {post_id}: "
            + " | ".join([p.split('.')[0] for p in prompts])
        )

        # Save manifest for VA or API posting later
        manifest = {
            "post_id": post_id,
            "timestamp": datetime.utcnow().isoformat(),
            "caption": caption,
            "images": image_paths,
            "prompts": prompts,
        }

        manifest_path = MANIFEST_DIR / f"post_{post_id}_manifest.json"
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)

        return manifest
