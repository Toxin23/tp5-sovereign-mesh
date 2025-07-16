#!/bin/bash
echo "🚀 TP5 Sovereign Visual Demo Suite"

echo "----------------------------------------"
echo "🖥️ 1. Launching Diagnostic Dashboard..."
(cd frontend/ && npm install && npm start &) 
sleep 3

echo "----------------------------------------"
echo "📡 2. Simulating Biometric Telemetry..."
bash scripts/simulate_signals.sh & 
sleep 5

echo "----------------------------------------"
echo "⚠️ 3. Triggering Override Timeline..."
bash scripts/trigger_override_demo.sh 
sleep 5

echo "----------------------------------------"
echo "🧬 4. Running MECP Consensus Simulation..."
bash scripts/simulate_mecp_vote.sh 
sleep 2

echo "✅ Visual Suite Complete"
echo "💠 Dashboard should now be live at http://localhost:3000"
