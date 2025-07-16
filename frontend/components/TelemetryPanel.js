import React, { useState, useEffect, useContext } from 'react';
import { TelemetryContext } from '../context/TelemetryContext';

const TelemetryPanel = () => {
  const { metrics, setMetrics, toggles } = useContext(TelemetryContext);

  useEffect(() => {
    const interval = setInterval(() => {
      fetch('/data/biometric_signals.json')
        .then(res => res.json())
        .then(data => setMetrics(data));
    }, 3000);
    return () => clearInterval(interval);
  }, []);

  if (!toggles.telemetry) return null;

  return (
    <div>
      <h3>🧠 Biometric Telemetry</h3>
      <ul>
        {metrics.map((m, i) => (
          <li key={i}>
            🩺 {m.pulse} bpm | 👁️ {m.gaze} | 🎙️ {m.tone}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default TelemetryPanel;
