import React, { useState, useEffect, useRef, useMemo } from 'react';
import Gauge from './components/Gauge'; 
import { AreaChart, Area, ResponsiveContainer, YAxis } from 'recharts';
import './App.css';

const GPS_BOUNDS = { lat: [43.7328, 43.7393], lon: [7.4215, 7.4365] };

function App() {
  const [telemetry, setTelemetry] = useState(null);
  const [trackPoints, setTrackPoints] = useState([]); 
  const [history, setHistory] = useState([]);
  const [rotation, setRotation] = useState(0);
  const lastGps = useRef({ lat: 0, lon: 0 });

  const getXY = useMemo(() => (lat, lon) => {
    if (!lat || !lon) return { x: 0, y: 0 };
    const x = ((lon - GPS_BOUNDS.lon[0]) / (GPS_BOUNDS.lon[1] - GPS_BOUNDS.lon[0])) * 280 + 10;
    const y = 300 - (((lat - GPS_BOUNDS.lat[0]) / (GPS_BOUNDS.lat[1] - GPS_BOUNDS.lat[0])) * 280 + 10);
    return { x, y };
  }, []);

  useEffect(() => {
    const socket = new WebSocket('ws://localhost:8000/ws/telemetry');
    
    socket.onmessage = (e) => {
      const payload = JSON.parse(e.data);
      if (payload.type === 'track_layout') {
        const mappedTrack = payload.points.map(p => getXY(p[0], p[1]));
        setTrackPoints(mappedTrack);
      } 
      else if (payload.type === 'telemetry') {
        const tele = payload.data;
        const dx = tele.gps.lon - lastGps.current.lon;
        const dy = tele.gps.lat - lastGps.current.lat;
        if (Math.abs(dx) > 0.00001) {
          setRotation(Math.atan2(-dy, dx) * (180 / Math.PI) + 90);
        }
        lastGps.current = tele.gps;
        setTelemetry(tele);
        setHistory(prev => [...prev, { v: tele.engine.speed }].slice(-60));
      }
    };
    return () => socket.close();
  }, [getXY]);

  if (!telemetry || trackPoints.length === 0) return <div className="loading">SYNCING REAL-TIME TRACK...</div>;

  const { engine, driver, session, tires, brakes } = telemetry;
  const carPos = getXY(telemetry.gps.lat, telemetry.gps.lon);

  return (
    <div className="f1-pro-dashboard">
      <header className="top-gauges">
        <div className="g-card">
          <small>SPEED</small>
          <Gauge value={engine.speed} max={360} size={100} color="#00d2ff" />
          <div className="g-val">{engine.speed}<span>km/h</span></div>
        </div>
        <div className="g-card">
          <small>ENGINE RPM</small>
          <Gauge value={engine.rpm} max={18000} size={120} color="#00d2ff" />
          <div className="g-val">{engine.rpm}</div>
        </div>
        <div className="g-card">
          <small>CORE TEMP</small>
          <div className="temp-bar"><div className="fill" style={{width:`${(engine.temp/130)*100}%`, background: engine.temp > 105 ? '#ff3b3b' : '#fbc02d'}}></div></div>
          <div className="g-val">{engine.temp.toFixed(1)}°C</div>
        </div>
      </header>

      <div className="center-layout">
        <aside className="panel-side">
          <h3>SYSTEMS</h3>
          <div className="item">FUEL <div className="b"><div className="f blue" style={{width:`${engine.fuel}%`}}></div></div></div>
          <div className="item">ERS <div className="b"><div className="f yellow" style={{width:`${engine.ers}%`}}></div></div></div>
          <div className="item">TYRES <div className="b"><div className="f green" style={{width:`${(tires.FL/120)*100}%`}}></div></div></div>
          <div className="item">BRAKES <div className="b"><div className="f red" style={{width:`${(brakes.FL/800)*100}%`}}></div></div></div>
          <div className="gear-box">GEAR <span>{driver.gear}</span></div>
        </aside>

        <main className="radar-view">
          <svg viewBox="0 0 300 300" preserveAspectRatio="xMidYMid meet">
            <polyline points={trackPoints.map(p => `${p.x},${p.y}`).join(' ')} className="t-neon-glow" />
            
            <g className="track-labels">
              <text x="25" y="210" transform="rotate(-15, 25, 210)">SAINTE-DÉVOTE</text>
              <text x="85" y="70">CASINO</text>
              <text x="165" y="30">MIRABEAU</text>
              <text x="240" y="60">HAIRPIN</text>
              <text x="270" y="145" transform="rotate(90, 270, 145)">TUNNEL</text>
              <text x="220" y="200">TABAC</text>
              <text x="125" y="280">LA RASCASSE</text>
              <text x="12" y="250" className="start-finish">FINISH</text>
            </g>

            <polyline points={trackPoints.map(p => `${p.x},${p.y}`).join(' ')} className="t-neon-line" />
            
            <g transform={`translate(${carPos.x}, ${carPos.y}) rotate(${rotation})`} className="car-f1">
              <path d="M-4,-11 L4,-11 L5,2 L3,13 L-3,13 L-5,2 Z" fill="#fff" />
              <rect x="-7" y="-1" width="3" height="5" fill="#111" />
              <rect x="4" y="-1" width="3" height="5" fill="#111" />
              <rect x="-8" y="7" width="4" height="6" fill="#111" />
              <rect x="4" y="7" width="4" height="6" fill="#111" />
              <circle cx="0" cy="0" r="1.5" fill="#00d2ff" /> 
            </g>
          </svg>
        </main>

        <aside className="panel-side">
          <h3>INPUTS</h3>
          <div className="item">THROTTLE <div className="b"><div className="f green" style={{width:`${driver.throttle}%`}}></div></div></div>
          <div className="item">BRAKE <div className="b"><div className="f red" style={{width:`${driver.brake}%`}}></div></div></div>
          <div className="lap-timer">
             <div className="time">{session.elapsed.toFixed(2)}s</div>
             <small>LAP {session.lap}</small>
          </div>
        </aside>
      </div>

      <footer className="footer-chart">
        <div className="chart-wrapper">
          <ResponsiveContainer width="100%" height="100%">
            <AreaChart data={history}>
              <YAxis domain={[0, 360]} hide />
              <Area type="monotone" dataKey="v" stroke="#00d2ff" fill="#00d2ff" fillOpacity={0.1} isAnimationActive={false} />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </footer>
    </div>
  );
}

export default App;