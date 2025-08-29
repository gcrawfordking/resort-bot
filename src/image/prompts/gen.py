import random

SETTINGS = [
    "a surreal beach at sunset",
    "a corporate boardroom with panoramic windows",
    "a luxury resort pool lit",
    "a tiki bar under soft lanterns",
    "inside the Federal Reserve vault"
]

SUBJECTS = [
    "businessmen debating while looking at a line graph",
    "a pile of stacked gold bars",
    "a bikini girl magazine",
    "tiki cocktail drinks with umbrellas and fruit",
    "a thick dossier labeled 'The Future of the Petrodollar'",
    "a glowing iPhone on a table",
    "bloated tourists in Hawaiian shirts"
]

def build_prompt():
    # Pick one setting
    setting = random.choice(SETTINGS)

    # Pick two distinct subjects
    subjects = random.sample(SUBJECTS, 2)

    # Build a strong, structured prompt for DALL·E
    prompt = f"""
    A surreal, photorealistic image set in {setting}.
    Include {subjects[0]} and {subjects[1]} in the scene, interacting in a mysterious way.
    The words "Resort Realism" should appear somewhere in the image.
    The overall mood should be surreal, eerie, and postmodern — but not haunted, grotesque, or dystopian.
    Render in ultra-realistic detail, high resolution.
    """
    return " ".join(prompt.split())  # compress whitespace for API
