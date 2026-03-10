from moviepy import *
from gtts import gTTS
import os

# -------------------------
# CONFIGURABLE PARAMETERS
# -------------------------
SLIDE_DURATION = 5
VIDEO_SIZE = (1280, 720)
FONT_SIZE = 50
BG_COLOR = (20, 20, 40)

INPUT_FILE = "input.txt"
OUTPUT_VIDEO = "output/explainer_video.mp4"


# -------------------------
# ERROR HANDLING
# -------------------------
if not os.path.exists(INPUT_FILE):
    raise Exception("Input file not found!")

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    text = f.read().strip()

if text == "":
    raise Exception("Input file is empty!")

slides = text.split("\n\n")

clips = []

os.makedirs("temp_audio", exist_ok=True)

# -------------------------
# CREATE SLIDES
# -------------------------
for i, slide in enumerate(slides):

    try:
        # TEXT TO SPEECH
        tts = gTTS(text=slide)
        audio_path = f"temp_audio/audio_{i}.mp3"
        tts.save(audio_path)

        audio = AudioFileClip(audio_path)

    except Exception:
        raise Exception("Text-to-Speech failed")

    duration = max(audio.duration, SLIDE_DURATION)

    try:
        # CREATE TEXT SLIDE
        txt_clip = TextClip(
            text=slide,
            font_size=FONT_SIZE,
            color="white",
            size=VIDEO_SIZE,
            method="caption"
        ).with_duration(duration)

    except Exception:
        raise Exception("Text rendering failed")

    # BACKGROUND
    bg = ColorClip(size=VIDEO_SIZE, color=BG_COLOR).with_duration(duration)

    # COMBINE TEXT + BACKGROUND
    video = CompositeVideoClip([
        bg,
        txt_clip.with_position("center")
    ])

    # ADD AUDIO
    video = video.with_audio(audio)

    clips.append(video)


# -------------------------
# COMBINE VIDEO
# -------------------------
try:
    final_video = concatenate_videoclips(clips)

    os.makedirs("output", exist_ok=True)

    final_video.write_videofile(
        OUTPUT_VIDEO,
        fps=24
    )

except Exception:
    raise Exception("Video rendering failed")

print("Video generated successfully:", OUTPUT_VIDEO)