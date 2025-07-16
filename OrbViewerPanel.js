import React, { useEffect, useState } from 'react';

const OrbViewerPanel = () => {
  const [orb, setOrb] = useState(null);

  useEffect(() => {
    fetch('/data/orb_manifest.json')
      .then(res => res.json())
      .then(data => setOrb(data));
  }, []);

  if (!orb) return null;

  return (
    <div style={{ background: "#e0dbff", padding: "1em", borderRadius: "8px" }}>
      <h3>🟣 Orb Manifest</h3>
      <p><strong>Timestamp:</strong> {orb.timestamp}</p>
      <p><strong>Pulse:</strong> {orb.pulse} bpm</p>
      <p><strong>Tone:</strong> {orb.tone}</p>
      <p><strong>Gaze:</strong> {orb.gaze}</p>
      <p><strong>Tokens:</strong> {orb.tokens.join(", ")}</p>
      <p><strong>Override:</strong> {orb.override_state}</p>
      <p><strong>Verdict Trace:</strong> {orb.verdict_trace}</p>
      <p><strong>Entropy Tag:</strong> {orb.entropy_tag}</p>
    </div>
  );
};

export default OrbViewerPanel;
