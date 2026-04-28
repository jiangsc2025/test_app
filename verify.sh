#!/bin/bash
echo "[Tester] Starting verification process..."

# Step 1: Run the app with a specific message
MESSAGE="Hello-from-Claude-Code"
python3 app.py "$MESSAGE"

# Step 2: Check if the output file contains the correct content
if [ -f "data/output.txt" ]; then
    CONTENT=$(cat data/output.txt)
    if [ "$CONTENT" == "$MESSAGE" ]; then
        echo "[Tester] ✅ SUCCESS: Content matches expected message!"
        exit 0
    else
        echo "[Tester] ❌ FAILURE: Content mismatch! Expected '$MESSAGE' but got '$CONTENT'"
        exit 1
    fi
else
    echo "[Tester] ❌ FAILURE: output.txt was not found!"
    exit 1
fi