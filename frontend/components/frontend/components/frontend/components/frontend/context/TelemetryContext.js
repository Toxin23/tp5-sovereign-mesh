import React, { createContext, useState } from 'react';
export const TelemetryContext = createContext();

export const TelemetryProvider = ({ children }) => {
  const [metrics, setMetrics] = useState([]);
  const [overrideLogs, setOverrideLogs] = useState([]);
  const [toggles, setToggles] = useState({
    telemetry: true,
    override: true,
    mecp: true
  });

  return (
    <TelemetryContext.Provider value={{ metrics, setMetrics, overrideLogs, setOverrideLogs, toggles, setToggles }}>
      {children}
    </TelemetryContext.Provider>
  );
};
