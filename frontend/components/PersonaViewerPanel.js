import React, { useEffect, useState } from 'react';

const PersonaViewerPanel = () => {
  const [persona, setPersona] = useState(null);

  useEffect(() => {
    fetch('/data/persona_export.json')
      .then(res => res.json())
      .then(data => setPersona(data));
  }, []);

  if (!persona) return null;

  return (
    <div>
      <h3>📁 Exported Persona Snapshot</h3>
      <p><strong>State:</strong> {persona.state}</p>
      <p><strong>Pulse:</strong> {persona.metrics.pulse} bpm</p>
      <p><strong>Tone:</strong> {persona.metrics.tone}</p>
      <p><strong>Gaze:</strong> {persona.metrics.gaze}</p>
      <p><strong>Identity Tokens:</strong> {persona.identity_tokens.join(", ")}</p>
    </div>
  );
};

export default PersonaViewerPanel;

