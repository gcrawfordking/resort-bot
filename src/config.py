import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Providers
IMAGE_PROVIDER = os.getenv("IMAGE_PROVIDER", "openai").lower()

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_IMAGE_API_URL = os.getenv("OPENAI_IMAGE_API_URL")

# Grok
GROK_API_KEY = os.getenv("GROK_API_KEY")
GROK_IMAGE_API_URL = os.getenv("GROK_IMAGE_API_URL")

# Outputs
ASSETS_DIR = Path(os.getenv("ASSETS_DIR", "./assets"))
IMAGE_DIR = Path(os.getenv("IMAGE_OUTPUT_DIR", ASSETS_DIR / "images"))
MANIFEST_DIR = Path(os.getenv("MANIFEST_OUTPUT_DIR", ASSETS_DIR / "manifests"))

IMAGE_DIR.mkdir(parents=True, exist_ok=True)
MANIFEST_DIR.mkdir(parents=True, exist_ok=True)
