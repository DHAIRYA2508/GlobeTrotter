import React, { useEffect, useState } from 'react';
import { apiClient } from '../api/client';
import { City } from '../types';
import { MapPin, Search, Star, Globe } from 'lucide-react';

export default function ExploreCities() {
  const [cities, setCities] = useState<City[]>([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);

  const fetchCities = async (query = '') => {
    try {
      const response = await apiClient.get(`/destinations?q=${query}`);
      const mapped = response.data.map((c: any) => ({
        id: c.CityId,
        name: c.CityName,
        country: c.country?.CountryName || 'Unknown Country',
        description: c.Description,
        heroImage: c.HeroImagePath,
        isPopular: c.IsPopular === 1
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

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    fetchCities(search);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      <div>
        <h1 className="gradient-text" style={{ fontSize: '2rem', marginBottom: '0.25rem' }}>Explore Cities</h1>
        <p style={{ color: 'var(--text-muted)' }}>Discover cities to add stopovers to your itineraries</p>
      </div>

      {/* Search Bar */}
      <form onSubmit={handleSearchSubmit} style={{ display: 'flex', gap: '1rem', maxWidth: '500px' }}>
        <div style={{ position: 'relative', flex: 1 }}>
          <Search size={18} style={{ position: 'absolute', left: '1rem', top: '50%', transform: 'translateY(-50%)', color: 'var(--text-muted)' }} />
          <input 
            type="text" 
            className="form-input" 
            style={{ paddingLeft: '2.5rem' }} 
            placeholder="Search by city name..." 
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
        <button type="submit" className="btn btn-primary">Search</button>
      </form>

      {loading ? (
        <div style={{ display: 'flex', minHeight: '50vh', alignItems: 'center', justifyContent: 'center' }}>
          <p style={{ color: 'var(--text-muted)' }}>Loading destinations...</p>
        </div>
      ) : cities.length === 0 ? (
        <div className="glass-card" style={{ textAlign: 'center', padding: '4rem 2rem' }}>
          <MapPin size={36} style={{ color: 'var(--text-muted)', marginBottom: '0.75rem' }} />
          <h3>No matching cities found</h3>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>Try searching with another name.</p>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1.5rem' }}>
          {cities.map((city: any) => (
            <div key={city.id} className="glass-card" style={{ padding: '0', overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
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
                    backgroundColor: 'rgba(15, 23, 42, 0.8)',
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
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
