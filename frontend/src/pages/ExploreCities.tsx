import React, { useEffect, useState } from 'react';
import { apiClient } from '../api/client';
import { City } from '../types';
import { MapPin, Search, Star, Globe, X, Info } from 'lucide-react';

export default function ExploreCities() {
  const [cities, setCities] = useState<City[]>([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);
  const [selectedCity, setSelectedCity] = useState<any | null>(null);

  const fetchCities = async (query = '') => {
    try {
      const response = await apiClient.get(`/destinations?q=${query}`);
      const mapped = response.data.map((c: any) => ({
        id: c.CityId,
        name: c.CityName,
        country: c.country?.CountryName || 'Global Destination',
        description: c.Description,
        heroImage: c.HeroImagePath,
        isPopular: c.IsPopular === 1,
        region: c.Region
      }));
      setCities(mapped);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchCities();
  }, []);

  const handleSearchChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const val = e.target.value;
    setSearch(val);
    fetchCities(val);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      <div>
        <h1 className="gradient-text" style={{ fontSize: '2rem', marginBottom: '0.25rem' }}>Explore Cities</h1>
        <p style={{ color: 'var(--text-muted)' }}>Discover cities and iconic destinations for your travel itineraries</p>
      </div>

      {/* Search Bar */}
      <div style={{ position: 'relative', maxWidth: '500px' }}>
        <Search size={18} style={{ position: 'absolute', left: '1rem', top: '50%', transform: 'translateY(-50%)', color: 'var(--text-muted)' }} />
        <input 
          type="text" 
          className="form-input" 
          style={{ paddingLeft: '2.5rem' }} 
          placeholder="Search by city name, country, or region..." 
          value={search}
          onChange={handleSearchChange}
        />
      </div>

      {loading ? (
        <div style={{ display: 'flex', minHeight: '50vh', alignItems: 'center', justifyContent: 'center' }}>
          <p style={{ color: 'var(--text-muted)' }}>Loading destinations...</p>
        </div>
      ) : cities.length === 0 ? (
        <div className="glass-card" style={{ textAlign: 'center', padding: '4rem 2rem' }}>
          <MapPin size={36} style={{ color: 'var(--text-muted)', marginBottom: '0.75rem' }} />
          <h3>No matching cities found</h3>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>Try searching with another term.</p>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1.5rem' }}>
          {cities.map((city: any) => (
            <div 
              key={city.id} 
              className="glass-card" 
              onClick={() => setSelectedCity(city)}
              style={{ padding: '0', overflow: 'hidden', display: 'flex', flexDirection: 'column', cursor: 'pointer', transition: 'transform 0.2s ease, border-color 0.2s ease' }}
              onMouseEnter={(e) => e.currentTarget.style.borderColor = 'var(--primary)'}
              onMouseLeave={(e) => e.currentTarget.style.borderColor = 'var(--border-color)'}
            >
              <div style={{ position: 'relative' }}>
                <img 
                  src={city.heroImage || 'https://images.unsplash.com/photo-1469854523086-cc02fe5d8800'} 
                  alt={city.name} 
                  style={{ width: '100%', height: '170px', objectFit: 'cover' }} 
                />
                {city.isPopular && (
                  <div style={{
                    position: 'absolute',
                    top: '0.75rem',
                    left: '0.75rem',
                    backgroundColor: 'rgba(15, 23, 42, 0.85)',
                    borderRadius: '20px',
                    padding: '0.25rem 0.65rem',
                    display: 'flex',
                    alignItems: 'center',
                    gap: '0.25rem',
                    fontSize: '0.7rem',
                    fontWeight: 'bold',
                    color: 'var(--accent)',
                    border: '1px solid var(--accent)'
                  }}>
                    <Star size={10} fill="var(--accent)" />
                    <span>POPULAR</span>
                  </div>
                )}
              </div>

              <div style={{ padding: '1.25rem', flex: 1, display: 'flex', flexDirection: 'column' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem', marginBottom: '0.25rem' }}>
                  <MapPin size={14} className="text-primary" />
                  <h3 style={{ fontSize: '1.15rem', margin: '0' }}>{city.name}</h3>
                </div>
                <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.05em', marginBottom: '0.75rem', display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                  <Globe size={12} />
                  <span>{city.country}</span>
                </div>
                <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem', flex: 1, lineHeight: '1.5' }}>
                  {city.description || 'Discover monuments, local landmarks, dining, and scenic views.'}
                </p>
                <div style={{ marginTop: '1rem', fontSize: '0.8rem', color: 'var(--primary)', fontWeight: 600, display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                  <Info size={12} />
                  <span>Click to view details</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* City Details Modal */}
      {selectedCity && (
        <div style={{
          position: 'fixed',
          inset: 0,
          backgroundColor: 'rgba(0,0,0,0.7)',
          backdropFilter: 'blur(6px)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          zIndex: 1000,
          padding: '1.5rem'
        }}>
          <div className="glass-card" style={{ maxWidth: '550px', width: '100%', padding: '0', overflow: 'hidden', position: 'relative' }}>
            <button 
              onClick={() => setSelectedCity(null)} 
              style={{ position: 'absolute', top: '1rem', right: '1rem', backgroundColor: 'rgba(0,0,0,0.6)', border: 'none', color: '#fff', borderRadius: '50%', width: '32px', height: '32px', display: 'flex', alignItems: 'center', justifyContent: 'center', cursor: 'pointer', zIndex: 10 }}
            >
              <X size={18} />
            </button>

            <img 
              src={selectedCity.heroImage || 'https://images.unsplash.com/photo-1469854523086-cc02fe5d8800'} 
              alt={selectedCity.name} 
              style={{ width: '100%', height: '220px', objectFit: 'cover' }} 
            />

            <div style={{ padding: '1.5rem' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.5rem' }}>
                <MapPin size={20} className="text-primary" />
                <h2 style={{ fontSize: '1.5rem', margin: 0 }}>{selectedCity.name}</h2>
              </div>

              <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '1rem' }}>
                📍 {selectedCity.country} • {selectedCity.region || 'Metropolitan Region'}
              </div>

              <p style={{ color: 'var(--text-main)', lineHeight: '1.6', marginBottom: '1.5rem' }}>
                {selectedCity.description || 'Famous global destination featuring historical landmarks, vibrant street culture, world-class culinary experiences, and breathtaking architecture.'}
              </p>

              <button onClick={() => setSelectedCity(null)} className="btn btn-primary" style={{ width: '100%' }}>
                Close Preview
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
