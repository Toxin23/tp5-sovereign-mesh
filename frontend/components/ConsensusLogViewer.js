import React, { useEffect, useState } from 'react';

const ConsensusLogViewer = () => {
  const [votes, setVotes] = useState([]);

  useEffect(() => {
    fetch('/data/mecp_votes.json')
      .then(res => res.json())
      .then(data => setVotes(data));
  }, []);

  return (
    <div>
      <h3>🗳️ MECP Consensus Log</h3>
      <ul style={{ padding: 0, listStyle: "none" }}>
        {votes.map((entry, index) => (
          <li key={index} style={{
            background: "#e6f7ff",
            marginBottom: "8px",
            padding: "8px",
            borderRadius: "6px"
          }}>
            Node-{entry.node}: {entry.verdict}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default ConsensusLogViewer;
