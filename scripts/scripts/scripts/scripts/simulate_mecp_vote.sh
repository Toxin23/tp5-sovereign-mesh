#!/bin/bash
echo "🧬 MECP Consensus Engine Simulation"
verdicts=("Stable Persona" "Benign Drift" "Override Required" "Entropy Spike")
for i in {1..6}
do
  v=${verdicts[$RANDOM % ${#verdicts[@]}]}
  echo "🗳️ Node-$i votes: $v"
  sleep 1
done
echo "✅ Final Verdict: Override Required"
