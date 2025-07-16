import React, { useContext } from 'react';
import { TelemetryContext } from '../context/TelemetryContext';

const TogglesPanel = () => {
  const { toggles, setToggles } = useContext(TelemetryContext);

  const toggle = key => {
    const newState = { ...toggles, [key]: !toggles[key] };
    setToggles(newState);
  };

  return (
    <div>
      <h4>🔧 Visual Module Toggles</h4>
      {Object.keys(toggles).map(key => (
        <label key={key}>
          <input
            type="checkbox"
            checked={toggles[key]}
            onChange={() => toggle(key)}
          />
          {key.toUpperCase()}
        </label>
      ))}
    </div>
  );
};

export default TogglesPanel;
