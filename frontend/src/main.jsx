import { StrictMode, useState } from 'react';
import { createRoot } from 'react-dom/client';
import {
  AlertTriangle,
  ArrowUpRight,
  CloudRain,
  Droplets,
  Gauge,
  MapPin,
  Search,
  Thermometer,
  Wind,
} from 'lucide-react';
import './styles.css';

const API_URL = (import.meta.env.VITE_API_URL || 'http://localhost:8000').replace(/\/$/, '');
const sampleCities = ['Karachi', 'Lahore', 'London', 'Miami'];
const riskKeys = [
  ['flood', 'Flood'],
  ['fire', 'Fire'],
  ['storm', 'Storm'],
  ['earthquake', 'Earthquake'],
  ['drought', 'Drought'],
];

function formatNumber(value, fallback = '—') {
  return typeof value === 'number' ? value.toFixed(1) : fallback;
}

function riskClass(level = '') {
  return level.toLowerCase().replace(' ', '-');
}

function App() {
  const [city, setCity] = useState('');
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  async function assessLocation(event, selectedCity = city) {
    event?.preventDefault();
    const location = selectedCity.trim();
    if (!location) {
      setError('Enter a city to begin your assessment.');
      return;
    }

    setLoading(true);
    setError('');
    try {
      const response = await fetch(`${API_URL}/assess`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ location }),
      });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload.detail || 'Assessment failed.');
      setResult(payload);
      setCity(location);
    } catch (requestError) {
      const hint = import.meta.env.DEV ? ' Make sure the backend is running on port 8000.' : '';
      setError(`${requestError.message}${hint}`);
    } finally {
      setLoading(false);
    }
  }

  const current = result?.weather?.current || {};
  const forecast = result?.weather?.forecast || {};
  const overallLevel = result?.risk_level || 'Awaiting data';

  return (
    <main className="app-shell">
      <video className="weather-video" autoPlay muted loop playsInline poster="https://images.unsplash.com/photo-1534088568595-a066f410bcda?auto=format&fit=crop&w=2200&q=80">
        <source src="https://cdn.coverr.co/videos/coverr-aerial-view-of-clouds-1573/1080p.mp4" type="video/mp4" />
      </video>
      <div className="video-wash" />

      <nav className="topbar">
        <a className="brand" href="/" aria-label="Atmos home">
          <span className="brand-mark"><CloudRain size={18} /></span>
          <span>atmos<span className="brand-dot">.</span></span>
        </a>
        <div className="status-pill"><span className="status-dot" /> live climate intelligence</div>
      </nav>

      <section className="hero">
        <div className="hero-copy">
          <p className="eyebrow">Climate risk intelligence</p>
          <h1>Know the weather<br /><em>before it arrives.</em></h1>
          <p className="hero-text">A clear read on live conditions and climate risks for the places that matter to you.</p>

          <form className="search-form" onSubmit={assessLocation}>
            <MapPin className="search-pin" size={19} />
            <input value={city} onChange={(event) => setCity(event.target.value)} placeholder="Enter a city..." aria-label="City" />
            <button type="submit" disabled={loading} aria-label="Search city">
              {loading ? <span className="spinner" /> : <Search size={18} />}
              <span>{loading ? 'Reading' : 'Assess'}</span>
            </button>
          </form>
          <div className="quick-searches">
            <span>Try</span>
            {sampleCities.map((sample) => <button type="button" key={sample} onClick={(event) => assessLocation(event, sample)}>{sample}</button>)}
          </div>
          {error && <p className="error-message"><AlertTriangle size={16} /> {error}</p>}
        </div>

        <div className="hero-meta">
          <div className="meta-line"><span>Powered by</span><strong>Pure logic + live weather</strong></div>
          <div className="meta-line"><span>Coverage</span><strong>18 global locations</strong></div>
        </div>
      </section>

      {result ? (
        <section className="dashboard" aria-live="polite">
          <div className="dashboard-heading">
            <div>
              <p className="eyebrow">Assessment ready</p>
              <h2>{result.location}, <span>{result.country}</span></h2>
            </div>
            <div className={`risk-badge ${riskClass(overallLevel)}`}><span className="risk-badge-label">Overall risk</span><strong>{overallLevel}</strong><ArrowUpRight size={18} /></div>
          </div>

          <div className="dashboard-grid">
            <article className="current-card panel">
              <div className="card-label"><span>Current conditions · Celsius</span><span className="live-label"><span className="status-dot" /> {result.simulated ? 'estimated' : 'live data'}</span></div>
              <div className="temperature"><Thermometer size={28} /><strong>{formatNumber(current.temperature)}°</strong><span>C</span></div>
              <p className="conditions">{current.conditions || 'Weather conditions unavailable'}</p>
              <div className="weather-stats">
                <div><Droplets size={17} /><span>Humidity</span><strong>{current.humidity ?? '—'}%</strong></div>
                <div><Wind size={17} /><span>Wind</span><strong>{formatNumber(current.wind_speed)} m/s</strong></div>
                <div><Thermometer size={17} /><span>Feels like</span><strong>{formatNumber(current.feels_like)}°C</strong></div>
                <div><Gauge size={17} /><span>Pressure</span><strong>{current.pressure ?? '—'} hPa</strong></div>
              </div>
            </article>

            <article className="summary-card panel">
              <div className="card-label"><span>Model readout</span><span className="model-tag">risk engine</span></div>
              <p className="summary">{result.summary}</p>
              <div className="summary-divider" />
              <div className="forecast-row"><span>24h rain forecast</span><strong>{forecast.rain_prediction_mm ?? '—'} mm</strong></div>
              <div className="forecast-row"><span>Peak wind</span><strong>{forecast.max_wind_speed ?? '—'} m/s</strong></div>
              <div className="forecast-row"><span>Temperature range · °C</span><strong>{forecast.min_temp ?? '—'}° — {forecast.max_temp ?? '—'}°</strong></div>
            </article>
          </div>

          <div className="section-title"><h3>Risk profile</h3><span>Five signals from the model</span></div>
          <div className="risk-grid">
            {riskKeys.map(([key, label]) => {
              const risk = result.risk_breakdown?.[key] || 'Unknown';
              return <div className={`risk-card panel ${riskClass(risk)}`} key={key}><span>{label}</span><strong>{risk}</strong><div className="risk-bar"><i style={{ width: `${risk === 'Extreme' ? 95 : risk === 'High' ? 75 : risk === 'Moderate' ? 48 : 22}%` }} /></div></div>;
            })}
          </div>

          <div className="bottom-grid">
            <article className="recommendations panel"><div className="card-label"><span>What to watch</span></div><ul>{result.recommendations?.slice(0, 4).map((item) => <li key={item}>{item}</li>)}</ul></article>
            <article className="coordinates panel"><div className="card-label"><span>Location signal</span><MapPin size={18} /></div><strong>{result.coordinates.lat.toFixed(2)}°N / {result.coordinates.lon.toFixed(2)}°E</strong><p>{result.country} · {result.location}</p></article>
          </div>
        </section>
      ) : (
        <section className="empty-state"><div className="empty-icon"><CloudRain size={25} /></div><p>Your forecast will appear here</p><span>Search a city to see its current conditions and climate risk profile.</span></section>
      )}
      <footer><span>ATMOS / CLIMATE RISK AGENT</span><span>Data for awareness, not emergency guidance.</span></footer>
    </main>
  );
}

createRoot(document.getElementById('root')).render(<StrictMode><App /></StrictMode>);
