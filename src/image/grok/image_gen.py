import aiohttp
import base64
import ssl
import certifi
import logging
import asyncio
from config import GROK_API_KEY, GROK_IMAGE_API_URL, IMAGE_DIR
from image.image_service import semaphore

logger = logging.getLogger(__name__)
ssl_context = ssl.create_default_context(cafile=certifi.where())

class GrokImageGenerator:
    def __init__(self):
        self.api_key = GROK_API_KEY
        self.api_url = GROK_IMAGE_API_URL

    async def generate_image(self, session, prompt: str, filename: str, retries: int = 5) -> str:
        payload = {
            "prompt": prompt,
            "size": "1024x1024"
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        async with semaphore:
            for attempt in range(retries):
                try:
                    async with session.post(self.api_url, json=payload, headers=headers, ssl=ssl_context) as resp:
                        if resp.status == 429:
                            retry_after = int(resp.headers.get("Retry-After", "30"))
                            logger.warning(f"⚠️ Grok rate-limited. Retrying in {retry_after}s…")
                            await asyncio.sleep(retry_after)
                            continue

                        if resp.status >= 500:
                            wait = 2 ** attempt
                            logger.warning(f"⚠️ Grok server error {resp.status}. Backing off {wait}s…")
                            await asyncio.sleep(wait)
                            continue

                        if resp.status != 200:
                            text = await resp.text()
                            logger.error(f"❌ Grok error [{resp.status}]: {text}")
                            raise RuntimeError(text)

                        data = await resp.json()
                        image_bytes = base64.b64decode(data["data"][0]["b64_json"])
                        file_path = IMAGE_DIR / filename
                        with open(file_path, "wb") as f:
                            f.write(image_bytes)
                        logger.info(f"✅ Grok image saved: {file_path}")
                        return str(file_path.resolve())

                except aiohttp.ClientError as e:
                    wait = 2 ** attempt
                    logger.warning(f"⚠️ Grok network error: {e}. Retrying in {wait}s…")
                    await asyncio.sleep(wait)

            raise RuntimeError(f"Grok failed after {retries} retries.")
