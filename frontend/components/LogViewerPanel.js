import React, { useState, useEffect } from 'react';

const LogViewerPanel = () => {
  const [logEntries, setLogEntries] = useState([]);

  useEffect(() => {
    fetch('/data/diagnostic_log.json')
      .then(res => res.json())
      .then(data => setLogEntries(data));
  }, []);

  return (
    <div>
      <h3>📄 Diagnostic Log Viewer</h3>
      <ul style={{ padding: 0, listStyle: "none" }}>
        {logEntries.map((entry, index) => (
          <li key={index} style={{
            background: "#f0f0f0",
            marginBottom: "8px",
            padding: "8px",
            borderRadius: "6px"
          }}>
            <strong>{entry.timestamp}</strong>: {entry.message}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default LogViewerPanel;
