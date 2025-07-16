#!/bin/bash
echo "📡 Biometric Signal Stream Activated"
for i in {1..5}
do
  pulse=$((RANDOM % 30 + 70))
  gaze=$(shuf -n1 -e stable erratic focused blurred)
  tone=$(shuf -n1 -e neutral anxious distracted agitated)
  echo "🧠 Pulse: $pulse bpm | Gaze: $gaze | Tone: $tone"
  sleep 2
done
