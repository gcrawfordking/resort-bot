import asyncio
from image.open_ai.image_gen import OpenAIImageGenerator
from image.grok.image_gen import GrokImageGenerator
import os

# Limit simultaneous image gen requests across all providers
MAX_CONCURRENT_REQUESTS = 2
semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

def get_primary_provider():
    provider = os.getenv("IMAGE_PROVIDER", "openai").lower()
    return OpenAIImageGenerator() if provider == "openai" else GrokImageGenerator()

def get_secondary_provider():
    provider = os.getenv("IMAGE_PROVIDER", "openai").lower()
    return GrokImageGenerator() if provider == "openai" else OpenAIImageGenerator()
