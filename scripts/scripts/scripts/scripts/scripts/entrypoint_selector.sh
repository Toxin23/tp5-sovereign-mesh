#!/bin/bash

echo "🔍 Checking for Python backend entrypoint..."
options=(main.py app.py server.py tp5.py api.py)

found=""

for file in "${options[@]}"; do
  if [ -f "$file" ]; then
    found="$file"
    break
  fi
done

if [ -n "$found" ]; then
  echo "✅ Auto-detected entrypoint: $found"
  python "$found"
else
  echo "⚠️ No entrypoint detected."
  echo "👉 Select one manually:"
  
  select choice in "${options[@]}"; do
    if [ -f "$choice" ]; then
      echo "✅ Running: $choice"
      python "$choice"
      break
    else
      echo "❌ '$choice' not found in backend directory."
    fi
  done
fi
