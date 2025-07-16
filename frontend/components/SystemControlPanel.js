import React, { useState } from 'react';

const SystemControlPanel = () => {
  const [output, setOutput] = useState("");

  const triggerModule = async (type) => {
    const res = await fetch(`http://localhost:8000/${type}`);
    const data = await res.json();
    setOutput(data.result);
  };

  return (
    <div>
      <h3>🧠 TP5 System Control</h3>
      <button onClick={() => triggerModule("optimize")}>Run Optimizer</button>
      <button onClick={() => triggerModule("protect")}>Run Guardian</button>
      <button onClick={() => triggerModule("verdict")}>Run Governance Verdict</button>
      <pre>{output}</pre>
    </div>
  );
};

export default SystemControlPanel;
