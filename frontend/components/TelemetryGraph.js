import { useEffect, useState } from 'react';

const TelemetryGraph = () => {
  const [graphData, setGraphData] = useState([]);

  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8080');
    ws.onmessage = (e) => {
      const data = JSON.parse(e.data);
      setGraphData(data);
    };
    return () => ws.close();
  }, []);

  const latestPulse = useMemo(() => graphData.at(-1)?.pulse || 0, [graphData]);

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
      <p>🧠 Latest Pulse: <strong>{latestPulse} bpm</strong></p>
    </div>
  );
};

export default TelemetryGraph;
