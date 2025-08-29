import asyncio
import logging
from image.carousel import generate_carousel_post

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

async def main():
    """
    Generates multiple Instagram-ready carousel posts in parallel.
    """
    total_posts = 3  # <-- change this to however many carousels you want
    tasks = [generate_carousel_post(i + 1) for i in range(total_posts)]
    manifests = await asyncio.gather(*tasks)

    logging.info("=== Generated Posts ===")
    for m in manifests:
        logging.info(f"\nPost {m['post_id']}")
        logging.info(f"Caption: {m['caption']}")
        logging.info(f"Images: {m['images']}")
        logging.info(f"Manifest: {m['post_id']}_manifest.json")

if __name__ == "__main__":
    asyncio.run(main())
