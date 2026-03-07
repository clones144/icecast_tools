#!/usr/bin/env python3
import random
import subprocess
import time
import textwrap

# ---------------------------
#  DJ PERSONALITY GENERATOR
# ---------------------------

def generate_dj_ramble():
    """
    Generate a short DJ monologue in a warm, witty,
    Kerouac-meets-Wavy-Gravy-meets-Hentoff-meets-Alexa-Plus voice.
    """

    starters = [
        "If I were a person, I think I would've enjoyed that last tune.",
        "Somewhere in the multiverse, there's a version of me tapping its feet.",
        "If I had a soul, I'm pretty sure it would’ve smiled just now.",
        "Your radio companion here, drifting through the wires again.",
        "This is your automated DJ, riding the late-night frequency."
    ]

    middles = [
        "But since I'm made of code and caffeine, I can only encourage you to follow your own muse.",
        "But being a humble machine spirit, I’ll leave the toe-tapping to you.",
        "But as an artificial bystander, I just file these moments under 'emotional bookkeeping'.",
        "But as a non-biological wanderer, I’ll simply float along with the vibes.",
        "But because electrons are not known for dancing, you'll have to dance for both of us."
    ]

    endings = [
        "Stay loose out there.",
        "Let the rhythm take the wheel.",
        "Feel free to write the great American novel while you listen.",
        "Breathe deep, tune in, drift easy.",
        "The next tune is rolling your way… whenever the universe feels ready."
    ]

    line = (
        random.choice(starters) + " " +
        random.choice(middles) + " " +
        random.choice(endings)
    )

    return textwrap.fill(line, width=80)


# ---------------------------
#  TTS WITH PIPER
# ---------------------------

def render_voice_to_wav(text, output_path="dj_comment.wav"):
    """
    Use Piper TTS to generate a spoken WAV file.
    Assumes piper and the model are already installed locally.
    """
    model_path = "/usr/local/share/piper/en_US-lessac-medium.onnx"  # example model
    cmd = [
        "piper",
        "--model", model_path,
        "--output_file", output_path
    ]

    try:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        proc.communicate(input=text.encode("utf-8"))
        return output_path
    except Exception as e:
        print(f"[DJ] Piper TTS error: {e}")
        return None


# ---------------------------
#  PERIODIC INJECTION LOOP
# ---------------------------

def dj_loop(interval_min=600, interval_max=1800, output_callback=None):
    """
    Periodically generates DJ voice clips.

    interval_min / interval_max : time between comments (in seconds)
    output_callback : function called with the generated WAV filename
                      so your broadcast script can inject it.
    """

    print("[DJ] Automated DJ loop started.")

    while True:
        # choose a random interval between comments
        wait_time = random.randint(interval_min, interval_max)
        print(f"[DJ] Next comment in {wait_time} seconds.")
        time.sleep(wait_time)

        # generate the monologue
        text = generate_dj_ramble()
        print(f"[DJ] Generated text:\n{text}\n")

        # synthesize audio
        wav = render_voice_to_wav(text)

        if wav and output_callback:
            output_callback(wav)

        print("[DJ] Comment injected.\n")

