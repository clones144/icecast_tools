#!/usr/bin/env python3
import os
import time
import random
import subprocess
from pathlib import Path

QUEUE_FILE = Path("/home/gross/radio/queue.txt")
ICECAST_URL = "icecast://source:Trump3t2026!@172.27.232.28:8000/rocketfm"

# Piper TTS command (adjust if your executable is named differently)
PIPER_CMD = ["piper", "--model", "/home/gross/models/en_US-amy-medium.onnx"]

# Every X songs, inject a DJ comment
DJ_EVERY = 4

KEROUAC_WAVY_LINES = [
    "Now that tune drifted by like a cloud over Route Sixty Six…",
    "If this was a smoky jazz club, I'd be nodding right along with you.",
    "Let the music carry you—tap a toe, lift a heart, write a novel if needed.",
    "I'm an automated DJ, but if I had feet, I'd be tapping them now.",
    "Somewhere out in the digital dusk, this music is glowing like neon.",
    "You and I, we’re just hitchhikers on the great American audio highway.",
    "If radios had souls, this one would be grinning.",
    "Turn it up, settle in, let the sound wash over your midnight dreams."
]

def generate_dj_audio(text, output_file="/tmp/dj_comment.wav"):
    """Generate DJ audio using Piper TTS."""
    print(f"[DJ] Generating voice line: {text}")
    with open(output_file, "wb") as f:
        subprocess.run(PIPER_CMD + ["--output", output_file], input=text.encode(), stdout=f)
    return output_file

def play_file(filepath):
    """Play a single MP3 to both RocketFM and Icecast."""
    print(f"[PLAY] {filepath}")

    cmd = [
        "ffmpeg", "-re", "-i", filepath,
        "-filter_complex", "asplit=2[a][b]",
        "-map", "[a]", "-f", "pulse",
        "alsa_output.usb-Griffin_Technology__Inc._RocketFM-00.analog-stereo",
        "-map", "[b]",
        "-content_type", "audio/mpeg",
        "-f", "mp3", ICECAST_URL,
        "-loglevel", "quiet"
    ]

    subprocess.run(cmd)

def play_dj_break():
    """Injects a DJ comment using Piper + ffmpeg."""
    line = random.choice(KEROUAC_WAVY_LINES)
    outfile = generate_dj_audio(line)

    print(f"[DJ] Playing automated DJ line.")

    subprocess.run([
        "ffmpeg", "-re", "-i", outfile,
        "-filter_complex", "asplit=2[a][b]",
        "-map", "[a]", "-f", "pulse",
        "alsa_output.usb-Griffin_Technology__Inc._RocketFM-00.analog-stereo",
        "-map", "[b]",
        "-content_type", "audio/mpeg",
        "-f", "mp3", ICECAST_URL,
        "-loglevel", "quiet"
    ])

def load_queue():
    """Load clean list of MP3 paths from queue file."""
    if not QUEUE_FILE.exists():
        print("[ERROR] Queue file missing.")
        return []

    with open(QUEUE_FILE) as f:
        lines = [l.strip() for l in f.readlines()]

    files = [l for l in lines if l and l.endswith(".mp3") and Path(l).exists()]
    print(f"[QUEUE] Loaded {len(files)} tracks.")
    return files

def main_loop():
    """Endless radio loop."""
    dj_counter = 0

    while True:
        playlist = load_queue()
        random.shuffle(playlist)

        for track in playlist:
            play_file(track)
            dj_counter += 1

            if dj_counter >= DJ_EVERY:
                play_dj_break()
                dj_counter = 0

        print("[LOOP] Starting playlist over…")


if __name__ == "__main__":
    main_loop()

