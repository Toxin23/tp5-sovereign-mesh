#!/bin/bash

echo "🔍 Checking persona snapshot..."
if test -f "frontend/data/persona_export.json"; then
    echo "✅ Persona snapshot found"
else
    echo "❌ Missing persona_export.json"
    exit 1
fi

echo "🔍 Checking signal integrity..."
if test -f "frontend/data/biometric_signals.json"; then
    echo "✅ Signal data present"
else
    echo "❌ Missing biometric_signals.json"
    exit 1
fi

echo "🔁 Checking orb manifest..."
if test -f "frontend/data/orb_manifest.json"; then
    echo "✅ Orb manifest found"
else
    echo "⚠️ No orbs minted yet"
fi

echo "🛡️ Vault node validated successfully."
