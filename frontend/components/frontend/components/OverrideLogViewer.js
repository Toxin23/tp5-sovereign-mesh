import React, { useState, useEffect, useContext } from 'react';
import { TelemetryContext } from '../context/TelemetryContext';

const OverrideLogViewer = () => {
  const { overrideLogs, setOverrideLogs, toggles } = useContext(TelemetryContext);

  useEffect(() => {
    const interval = setInterval(() => {
      fetch('/data/override_events.json')
        .then(res => res.json())
        .then(data => setOverrideLogs(data));
    }, 3000);
    return () => clearInterval(interval);
  }, []);

  if (!toggles.override) return null;

  return (
    <div>
      <h3>⚠️ Override Log</h3>
      <ul>
        {overrideLogs.map((e, i) => (
          <li key={i}>
            [{e.timestamp}] → {e.event}
            {e.score ? ` (${e.score}%)` : ''}
            {e.node ? ` Node: ${e.node}` : ''}
            {e.duration ? ` Timer: ${e.duration}` : ''}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default OverrideLogViewer;
