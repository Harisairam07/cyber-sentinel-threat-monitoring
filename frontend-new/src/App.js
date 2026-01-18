import React, { useState, useEffect } from 'react';
import io from 'socket.io-client';
import { toast, ToastContainer } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';
import ChartComponent from './ChartComponent';  // Ensure this file exists in src/
import './App.css';
import logo from './logo.svg';

// Connect to SocketIO server
const socket = io.connect('http://127.0.0.1:5000');

function App() {
  // State for real-time system metrics (for chart)
  const [cpuValue, setCpuValue] = useState(0);

  // States for threat logs and form
  const [threats, setThreats] = useState([]);
  const [newThreat, setNewThreat] = useState({ timestamp: '', severity: '', description: '' });
  const [error, setError] = useState(null);
  const [selectedThreat, setSelectedThreat] = useState(null);

  // Fetch threat logs from backend on component mount
  useEffect(() => {
    fetch('http://127.0.0.1:5000/api/threats', {
      method: 'GET',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include', // Include session cookies if needed
    })
      .then(response => response.json())
      .then(data => setThreats(data))
      .catch(err => {
        setError(err.message);
      });

    // Listen for real-time system metrics via SocketIO
    socket.on('system_metrics', (data) => {
      setCpuValue(data.cpu);
    });

    return () => socket.off('system_metrics');
  }, []);

  // Simulate an incident alert after 5 seconds (for demo purposes)
  useEffect(() => {
    const timer = setTimeout(() => {
      toast.warn('Warning: Unusual network activity detected!');
    }, 5000);
    return () => clearTimeout(timer);
  }, []);

  // Update new threat form state when any input changes
  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setNewThreat(prevThreat => ({ ...prevThreat, [name]: value }));
  };

  // Submit new threat; POST to backend and then refresh threat logs
  const handleSubmit = (e) => {
    e.preventDefault();

    fetch('http://127.0.0.1:5000/api/threats', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      body: JSON.stringify(newThreat),
    })
      .then(response => response.json())
      .then(data => {
        toast.success(`Threat added. Predicted risk: ${data.predicted_risk}`);
        // Refresh the threat logs after adding a new threat
        return fetch('http://127.0.0.1:5000/api/threats', { method: 'GET' });
      })
      .then(response => response.json())
      .then(data => setThreats(data))
      .catch(err => setError(err.message));
  };

  // Set the threat to view its details
  const handleViewDetails = (threat) => {
    setSelectedThreat(threat);
  };

  return (
    <div className="App">
      <ToastContainer />
      <header className="App-header">
        <img src={logo} className="App-logo" alt="logo" />
        <h1>CyberSentinel Dashboard</h1>
        <p>Real-Time System Metrics & Threat Monitoring Platform</p>

        {/* Real-Time Metrics Section */}
        <div className="system-metrics">
          <p>Current CPU Usage: {cpuValue}%</p>
          {/* Render the chart for CPU usage */}
          <ChartComponent newCpuValue={cpuValue} />
        </div>

        {/* Display error messages, if any */}
        {error && <p style={{ color: 'red' }}>{error}</p>}

        {/* Threat Logs Section */}
        <div className="threat-logs">
          <h2>Threat Logs</h2>
          <div className="threats-container">
            {threats.length > 0 ? (
              threats.map(threat => (
                <div className="threat-card" key={threat.id} onClick={() => handleViewDetails(threat)}>
                  <strong>{threat.severity}</strong>: {threat.description} <br />
                  <small>Timestamp: {threat.timestamp}</small>
                </div>
              ))
            ) : (
              <p>No threats found.</p>
            )}
          </div>
        </div>

        {/* View Selected Threat Details */}
        {selectedThreat && (
          <div className="threat-details">
            <h2>Threat Details</h2>
            <p><strong>Timestamp:</strong> {selectedThreat.timestamp}</p>
            <p><strong>Severity:</strong> {selectedThreat.severity}</p>
            <p><strong>Description:</strong> {selectedThreat.description}</p>
          </div>
        )}

        {/* Add New Threat Form */}
        <div className="new-threat-form">
          <h2>Add New Threat</h2>
          <form onSubmit={handleSubmit}>
            <label>Timestamp:
              <input type="text" name="timestamp" value={newThreat.timestamp} onChange={handleInputChange} placeholder="YYYY-MM-DD HH:MM:SS" required />
            </label>
            <br />
            <label>Severity:
              <input type="text" name="severity" value={newThreat.severity} onChange={handleInputChange} placeholder="Low / Medium / High" required />
            </label>
            <br />
            <label>Description:
              <input type="text" name="description" value={newThreat.description} onChange={handleInputChange} placeholder="Description of threat" required />
            </label>
            <br />
            <button type="submit" className="App-button">Add Threat</button>
          </form>
        </div>
      </header>
    </div>
  );
}

export default App;
