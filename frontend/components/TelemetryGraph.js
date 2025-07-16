import React, { useEffect, useState, useContext } from 'react';
import { LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, ResponsiveContainer } from 'recharts';
import { TelemetryContext } from '../context/TelemetryContext';

const TelemetryGraph = () => {
  const { metrics, toggles } = useContext(TelemetryContext);

  const [graphData, setGraphData] = useState([]);

  useEffect(() => {
    if (!toggles.telemetry) return;

    const interval = setInterval(() => {
      fetch('/data/biometric_signals.json')
        .then(res => res.json())
        .then(data => setGraphData(data));
    }, 3000);

    return () => clearInterval(interval);
  }, [toggles.telemetry]);

  if (!toggles.telemetry || graphData.length === 0) return null;

  return (
    <div>
      <h3>📊 Pulse Telemetry Chart</h3>
      <ResponsiveContainer width="100%" height={250}>
        <LineChart data={graphData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="timestamp" />
          <YAxis domain={[60, 120]} />
          <Tooltip />
          <Line type="monotone" dataKey="pulse" stroke="#8884d8" dot={false} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default TelemetryGraph;
