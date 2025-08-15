import os
from dotenv import load_dotenv
from video.merge import merge_image_audio_to_video
from caption.generate import generate_caption

load_dotenv()

image = "assets/images/drumMachineSolo.jpg"     # use your file name
audio = "assets/audio/nyc_sludgeClav.mp3"
output = "assets/output/sample_video.mp4"

caption = generate_caption(
    os.path.basename(audio),
    os.path.basename(image),
    prompt_name="default"  # Replace with account theme name later
)

print("\n📝 Generated Caption:\n", caption)

#merge_image_audio_to_video(image, audio, output)