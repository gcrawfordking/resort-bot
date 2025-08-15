import os
from proxies.openai_client import chat

def load_prompt(prompt_name="default"):
    prompt_path = f"src/caption/prompts/{prompt_name}.txt"
    if not os.path.exists(prompt_path):
        raise FileNotFoundError(f"Prompt '{prompt_name}' not found at {prompt_path}")

    with open(prompt_path, "r") as f:
        return f.read()

def generate_caption(audio_filename, image_filename, prompt_name="default"):
    template = load_prompt(prompt_name)
    filled_prompt = template.format(audio=audio_filename, image=image_filename)

    return chat(filled_prompt)