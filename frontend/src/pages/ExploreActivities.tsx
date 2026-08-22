import React, { useEffect, useState } from 'react';
import { apiClient } from '../api/client';
import { Activity, City } from '../types';
import { Activity as ActIcon, Search, DollarSign, Clock, Tag, X, Info } from 'lucide-react';

interface Category {
  CategoryId: string;
  CategoryName: string;
}

export default function ExploreActivities() {
  const [activities, setActivities] = useState<Activity[]>([]);
  const [cities, setCities] = useState<City[]>([]);
  const [categories, setCategories] = useState<Category[]>([]);
  const [search, setSearch] = useState('');
  const [selectedCityId, setSelectedCityId] = useState('');
  const [selectedCategoryId, setSelectedCategoryId] = useState('');
  const [loading, setLoading] = useState(true);
  const [selectedActivity, setSelectedActivity] = useState<any | null>(null);

  const fetchActivities = async (query = '', cityId = '', categoryId = '') => {
    try {
      const response = await apiClient.get(
        `/activities?q=${query}&city_id=${cityId}&category_id=${categoryId}`
      );
      const mapped = response.data.map((a: any) => ({
        id: a.ActivityId,
        title: a.Title,
        cityId: a.CityId,
        category: a.category?.CategoryName || 'Sightseeing',
        estimatedCost: Number(a.EstimatedCost),
        durationMinutes: Number(a.DurationMinutes),
        image: a.ImagePath,
        description: a.Description,
        currency: a.Currency || 'USD'
      }));
      setActivities(mapped);
    } catch (err) {
      console.error(err);
    }
  };

  const fetchMetadata = async () => {
    try {
      const citiesRes = await apiClient.get('/destinations');
      const mappedCities = citiesRes.data.map((c: any) => ({
        id: c.CityId,
        name: c.CityName,
        country: c.country?.CountryName || 'Global'
      }));
      setCities(mappedCities);

      setCategories([
        { CategoryId: 'cat-act-001', CategoryName: 'Sightseeing & Landmarks' },
        { CategoryId: 'cat-act-002', CategoryName: 'Food & Dining' },
        { CategoryId: 'cat-act-003', CategoryName: 'Arts & Culture' },
        { CategoryId: 'cat-act-004', CategoryName: 'Outdoor & Adventure' },
        { CategoryId: 'cat-act-005', CategoryName: 'Shopping & Leisure' }
      ]);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchMetadata();
    fetchActivities();
  }, []);

  const handleSearchChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const val = e.target.value;
    setSearch(val);
    fetchActivities(val, selectedCityId, selectedCategoryId);
  };

  const handleCityChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const val = e.target.value;
    setSelectedCityId(val);
    fetchActivities(search, val, selectedCategoryId);
  };

  const handleCategoryChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const val = e.target.value;
    setSelectedCategoryId(val);
    fetchActivities(search, selectedCityId, val);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      <div>
        <h1 className="gradient-text" style={{ fontSize: '2rem', marginBottom: '0.25rem' }}>Explore Activities</h1>
        <p style={{ color: 'var(--text-muted)' }}>Discover sightseeing points, food walks, museum passes, and outdoor tours</p>
      </div>

      {/* Filter and Search Bar */}
      <div style={{ 
        display: 'flex', 
        gap: '1rem', 
        flexWrap: 'wrap', 
        backgroundColor: 'rgba(255,255,255,0.02)',
        border: '1px solid var(--border-color)',
        padding: '1.25rem',
        borderRadius: '12px'
      }}>
        <div style={{ position: 'relative', flex: 2, minWidth: '220px' }}>
          <Search size={18} style={{ position: 'absolute', left: '1rem', top: '50%', transform: 'translateY(-50%)', color: 'var(--text-muted)' }} />
          <input 
            type="text" 
            className="form-input" 
            style={{ paddingLeft: '2.5rem' }} 
            placeholder="Search activity title or description..." 
            value={search}
            onChange={handleSearchChange}
          />
        </div>

        <div style={{ flex: 1, minWidth: '150px' }}>
          <select className="form-select" value={selectedCityId} onChange={handleCityChange}>
            <option value="">-- all cities --</option>
            {cities.map(c => (
              <option key={c.id} value={c.id}>{c.name}</option>
            ))}
          </select>
        </div>

        <div style={{ flex: 1, minWidth: '150px' }}>
          <select className="form-select" value={selectedCategoryId} onChange={handleCategoryChange}>
            <option value="">-- all categories --</option>
            {categories.map(c => (
              <option key={c.CategoryId} value={c.CategoryId}>{c.CategoryName}</option>
            ))}
          </select>
        </div>
      </div>

      {loading ? (
        <div style={{ display: 'flex', minHeight: '50vh', alignItems: 'center', justifyContent: 'center' }}>
          <p style={{ color: 'var(--text-muted)' }}>Loading activities...</p>
        </div>
      ) : activities.length === 0 ? (
        <div className="glass-card" style={{ textAlign: 'center', padding: '4rem 2rem' }}>
          <ActIcon size={36} style={{ color: 'var(--text-muted)', marginBottom: '0.75rem' }} />
          <h3>No matching activities found</h3>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>Try adjusting your filters or search term.</p>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1.5rem' }}>
          {activities.map((act: any) => (
            <div 
              key={act.id} 
              className="glass-card" 
              onClick={() => setSelectedActivity(act)}
              style={{ padding: '0', overflow: 'hidden', display: 'flex', flexDirection: 'column', cursor: 'pointer', transition: 'transform 0.2s ease, border-color 0.2s ease' }}
              onMouseEnter={(e) => e.currentTarget.style.borderColor = 'var(--primary)'}
              onMouseLeave={(e) => e.currentTarget.style.borderColor = 'var(--border-color)'}
            >
              <img 
                src={act.image || 'https://images.unsplash.com/photo-1469854523086-cc02fe5d8800'} 
                alt={act.title} 
                style={{ width: '100%', height: '160px', objectFit: 'cover' }} 
              />

              <div style={{ padding: '1.25rem', flex: 1, display: 'flex', flexDirection: 'column' }}>
                <h3 style={{ fontSize: '1.15rem', marginBottom: '0.5rem' }}>{act.title}</h3>
                <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginBottom: '0.75rem' }}>
                  <span style={{ fontSize: '0.7rem', backgroundColor: 'rgba(59,130,246,0.15)', color: 'var(--primary)', padding: '0.2rem 0.5rem', borderRadius: '4px', display: 'inline-flex', alignItems: 'center', gap: '0.25rem', fontWeight: 600 }}>
                    <Tag size={10} />
                    <span>{act.category}</span>
                  </span>
                </div>
                
                <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem', flex: 1, marginBottom: '1.25rem' }}>
                  {act.description || 'Iconic landmark sightseeing tour and local experience.'}
                </p>

                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: '0.8rem', color: 'var(--text-muted)', borderTop: '1px solid var(--border-color)', paddingTop: '0.75rem' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                    <Clock size={12} />
                    <span>{act.durationMinutes} min</span>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem', fontWeight: 'bold', color: 'var(--text-main)' }}>
                    <span>{act.currency} {act.estimatedCost.toFixed(2)}</span>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Activity Details Modal */}
      {selectedActivity && (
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
              onClick={() => setSelectedActivity(null)} 
              style={{ position: 'absolute', top: '1rem', right: '1rem', backgroundColor: 'rgba(0,0,0,0.6)', border: 'none', color: '#fff', borderRadius: '50%', width: '32px', height: '32px', display: 'flex', alignItems: 'center', justifyContent: 'center', cursor: 'pointer', zIndex: 10 }}
            >
              <X size={18} />
            </button>

            <img 
              src={selectedActivity.image || 'https://images.unsplash.com/photo-1469854523086-cc02fe5d8800'} 
              alt={selectedActivity.title} 
              style={{ width: '100%', height: '220px', objectFit: 'cover' }} 
            />

            <div style={{ padding: '1.5rem' }}>
              <span style={{ fontSize: '0.75rem', backgroundColor: 'rgba(59,130,246,0.15)', color: 'var(--primary)', padding: '0.25rem 0.6rem', borderRadius: '4px', fontWeight: 600, display: 'inline-block', marginBottom: '0.5rem' }}>
                {selectedActivity.category}
              </span>
              <h2 style={{ fontSize: '1.5rem', marginBottom: '0.75rem' }}>{selectedActivity.title}</h2>

              <p style={{ color: 'var(--text-main)', lineHeight: '1.6', marginBottom: '1.5rem' }}>
                {selectedActivity.description || 'Guided entrance into historical landmarks, scenic walks, and local cultural experiences.'}
              </p>

              <div style={{ display: 'flex', justifyContent: 'space-between', padding: '0.75rem 1rem', backgroundColor: 'rgba(255,255,255,0.04)', borderRadius: '8px', marginBottom: '1.5rem' }}>
                <div>
                  <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Estimated Duration</span>
                  <div style={{ fontWeight: 'bold', marginTop: '0.2rem' }}>⏱️ {selectedActivity.durationMinutes} Minutes</div>
                </div>
                <div>
                  <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Approx. Ticket Price</span>
                  <div style={{ fontWeight: 'bold', color: 'var(--primary)', marginTop: '0.2rem' }}>💰 {selectedActivity.currency} {selectedActivity.estimatedCost.toFixed(2)}</div>
                </div>
              </div>

              <button onClick={() => setSelectedActivity(null)} className="btn btn-primary" style={{ width: '100%' }}>
                Close Activity Details
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
