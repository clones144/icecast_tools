#!/usr/bin/env bash
# Usage: ./add_to_queue.sh somefile.mp3
# Appends the file to a simple text queue that the player script will loop.

QUEUE_FILE="$HOME/rocketfm_queue.txt"

if [ $# -ne 1 ]; then
    echo "Usage: $0 <audio-file>" >&2
    exit 1
fi

FILE="$1"

if [ ! -f "$FILE" ]; then
    echo "Error: file not found: $FILE" >&2
    exit 1
fi

# Store absolute path so it still works if you run from other directories
ABS_PATH="$(readlink -f "$FILE")"

echo "$ABS_PATH" >> "$QUEUE_FILE"
echo "Added to queue: $ABS_PATH"
echo "Current queue is stored in: $QUEUE_FILE"

