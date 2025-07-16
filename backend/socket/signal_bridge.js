const WebSocket = require('ws');
const fs = require('fs');

const server = new WebSocket.Server({ port: 8080 });
console.log("🔌 Signal bridge active on ws://localhost:8080");

server.on('connection', ws => {
  const data = JSON.parse(fs.readFileSync('./frontend/data/biometric_signals.json'));
  ws.send(JSON.stringify(data));
});
