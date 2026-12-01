#!/bin/sh

# Annotation Tool
# Change to the directory where this script is located
cd "$(dirname "$0")" || exit 1

echo "============================================"
echo "Starting the annotation tool..."
echo
echo "Please keep this terminal window open while annotating."
echo "When you are finished, return to this window"
echo "and press Ctrl+C to stop Label Studio."
echo "============================================"
echo

# Get the current working directory
CURRENT_DIR="$(pwd)"

# Set LABEL_STUDIO_DATA_DIR to <current directory>/label_studio_data
export LABEL_STUDIO_BASE_DATA_DIR="$CURRENT_DIR/label_studio_data"

# Run Label Studio
label-studio start