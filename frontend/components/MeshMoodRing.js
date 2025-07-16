import React, { useEffect, useState } from 'react';

const MeshMoodRing = () => {
  const [pulse, setPulse] = useState(0);
  const [verdict, setVerdict] = useState("Stable");

  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8080');
    ws.onmessage = (e) => {
      const data = JSON.parse(e.data);
      if (data.length) {
        const latest = data[data.length - 1];
        setPulse(latest.pulse);
        setVerdict(latest.verdict || "Stable");
      }
    };
    return () => ws.close();
  }, []);

  const getMoodColor = () => {
    if (verdict.includes("Override") || pulse > 90) return "#ff4d4f";     // Red
    if (pulse > 80) return "#faad14";                                     // Orange
    return "#52c41a";                                                     // Green
  };

  return (
    <div style={{
      backgroundColor: getMoodColor(),
      color: "#fff",
      padding: "1em",
      borderRadius: "8px",
      textAlign: "center",
      fontWeight: "bold"
    }}>
      🧬 TP5 Mood: {verdict.includes("Override") ? "Override Active" : "System Stable"}
      <br />
      ❤️ Pulse: {pulse} bpm
    </div>
  );
};

export default MeshMoodRing;
