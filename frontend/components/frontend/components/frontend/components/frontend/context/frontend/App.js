import React from 'react';
import TelemetryPanel from './components/TelemetryPanel';
import OverrideLogViewer from './components/OverrideLogViewer';
import TogglesPanel from './components/TogglesPanel';
import { TelemetryProvider } from './context/TelemetryContext';

function App() {
  return (
    <TelemetryProvider>
      <div className="App">
        <h2>🌐 TP5 Sovereign Dashboard</h2>
        <TogglesPanel />
        <TelemetryPanel />
        <OverrideLogViewer />
      </div>
    </TelemetryProvider>
  );
}

export default App;
