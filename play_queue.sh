#!/usr/bin/env bash

QUEUE_FILE="$HOME/rocketfm_queue.txt"

# 🔧 Adjust these to match your existing setup:
ICECAST_URL="icecast://source:Trump3t2026!@172.27.232.28:8000/rocketfm"
ROCKETFM_SINK="alsa_output.usb-Griffin_Technology__Inc._RocketFM-00.analog-stereo"

if [ ! -f "$QUEUE_FILE" ]; then
    echo "Queue file not found, creating: $QUEUE_FILE"
    touch "$QUEUE_FILE"
fi

echo "Using queue: $QUEUE_FILE"
echo "Streaming to: $ICECAST_URL"
echo

while true; do
    if [ ! -s "$QUEUE_FILE" ]; then
        echo "Queue is empty. Waiting for tracks to be added..."
        sleep 10
        continue
    fi

    echo "Starting new pass through queue..."
    # Read the queue from top to bottom
    while IFS= read -r TRACK; do
        # Skip blank lines
        [ -z "$TRACK" ] && continue

        if [ ! -f "$TRACK" ]; then
            echo "Missing file (skipping): $TRACK"
            continue
        fi

        echo "Now playing: $TRACK"

        ffmpeg -re -i "$TRACK" \
            -filter_complex "asplit=2[a][b]" \
            -map "[a]" -f pulse "$ROCKETFM_SINK" \
            -map "[b]" -content_type audio/mpeg -f mp3 "$ICECAST_URL"

        # When ffmpeg finishes that file, we move on to the next line
        echo "Finished: $TRACK"
    done < "$QUEUE_FILE"

    echo "Reached end of queue, looping back to top..."
done

