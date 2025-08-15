import os
from moviepy.editor import *

def merge_image_audio_to_video(image_path, audio_path, output_path):
    print(f"Merging:\n- Image: {image_path}\n- Audio: {audio_path}")
    
    audio_clip = AudioFileClip(audio_path)
    duration = audio_clip.duration

    image_clip = ImageClip(image_path, duration=duration)
    image_clip = image_clip.set_audio(audio_clip)
    image_clip = image_clip.set_duration(duration)
    image_clip = image_clip.set_fps(24)

    image_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')

    print(f"✅ Saved video to: {output_path}")
