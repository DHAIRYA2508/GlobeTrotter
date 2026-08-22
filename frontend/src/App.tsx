import React from 'react';

export default function App() {
  return (
    <div style={{ padding: '2rem', textAlign: 'center' }}>
      <h1>🌍 GlobeTrotter</h1>
      <p style={{ color: '#94a3b8', marginTop: '0.5rem' }}>
        Personalized Multi-City Travel Planning Platform
      </p>
      <div style={{ marginTop: '2rem', display: 'flex', gap: '1rem', justifyContent: 'center' }}>
        <a 
          href="https://github.com/DHAIRYA2508/GlobeTrotter" 
          target="_blank" 
          rel="noopener noreferrer"
          style={{ color: '#2563eb', textDecoration: 'underline' }}
        >
          GitHub Repository
        </a>
      </div>
    </div>
  );
}
