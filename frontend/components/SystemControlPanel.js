import React, { useState } from 'react';

const VerdictBadge = ({ verdict }) => {
  const severity = verdict.includes("Override") ? "danger"
                  : verdict.includes("Stable") ? "success"
                  : "warning";

  const colors = {
    danger: "#ff4d4f",
    success: "#52c41a",
    warning: "#faad14"
  };

  return (
    <span style={{
      backgroundColor: colors[severity],
      color: "#fff",
      padding: "4px 8px",
      borderRadius: "6px",
      fontWeight: "bold"
    }}>
      {verdict}
    </span>
  );
};

const SystemControlPanel = () => {
  const [output, setOutput] = useState("");
  const [verdict, setVerdict] = useState("");

  const triggerModule = async (type) => {
    try {
      const res = await fetch(`http://localhost:8000/${type}`);
      const data = await res.json();
      setOutput(data.result);
      if (type === "verdict") setVerdict(data.result);
    } catch (err) {
      setOutput("❌ Error triggering module");
    }
  };

  return (
    <div style={{ marginTop: "1em", padding: "1em", border: "1px solid #ccc", borderRadius: "6px" }}>
      <h3>🧠 TP5 System Control Panel</h3>
      <div style={{ display: "flex", gap: "10px", marginBottom: "1em" }}>
        <button onClick={() => triggerModule("optimize")}>Run Optimizer</button>
        <button onClick={() => triggerModule("protect")}>Run Guardian</button>
        <button onClick={() => triggerModule("verdict")}>Run Governance AI</button>
      </div>
      {verdict && <div>🧮 Verdict: <VerdictBadge verdict={verdict} /></div>}
      <pre style={{ backgroundColor: "#f5f5f5", padding: "1em", borderRadius: "6px" }}>{output}</pre>
    </div>
  );
};

useEffect(() => {
  if (verdict.includes("Override")) {
    setOutput(prev => prev + "\n🔁 Toggling off telemetry module...");
    // Call toggle context handler here, e.g., toggles.telemetry = false;
    fetch('/scripts/export_persona.py');  // Stub endpoint or file path
    setOutput(prev => prev + "\n📁 Persona export initiated.");
  }
}, [verdict]);

setTimeout(() => fetch("http://localhost:8000/recover"), 10000);

@app.get("/recover")
def run_recovery():
    output = subprocess.check_output(["python", "apm_kernel/recovery_protocol.py"])
    return {"result": output.decode()}

import React, { useState, useEffect } from 'react';

const CountdownTimer = ({ seconds, onComplete }) => {
  const [remaining, setRemaining] = useState(seconds);

  useEffect(() => {
    if (remaining === 0) {
      onComplete();
      return;
    }
    const timer = setTimeout(() => setRemaining(remaining - 1), 1000);
    return () => clearTimeout(timer);
  }, [remaining]);

  return <p>⏳ Recovery in {remaining}s…</p>;

};

const triggerOrb = async () => {
  const res = await fetch("http://localhost:8000/create-orb");
  const data = await res.json();
  setOutput(data.result + "\n🟣 Trust Orb created.");
};

<button onClick={triggerOrb}>🟣 Mint Orb</button>


const [showCountdown, setShowCountdown] = useState(false);

useEffect(() => {
  if (verdict.includes("Override")) {
    setOutput(prev => prev + "\n🔁 Toggling off telemetry module...");
    fetch("/export");
    setOutput(prev => prev + "\n📁 Persona export initiated.");

    setShowCountdown(true);
  }
}, [verdict]);

{showCountdown && (
  <CountdownTimer seconds={10} onComplete={() => {
    fetch("/recover");
    setOutput(prev => prev + "\n✅ Recovery protocol triggered.");
    setShowCountdown(false);
  }} />
)}


export default SystemControlPanel;

