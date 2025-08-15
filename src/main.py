import os
from dotenv import load_dotenv
from video.merge import merge_image_audio_to_video

load_dotenv()

image = "assets/images/drumMachineSolo.jpg"     # use your file name
audio = "assets/audio/nyc_sludgeClav.mp3"
output = "assets/output/sample_video.mp4"

merge_image_audio_to_video(image, audio, output)