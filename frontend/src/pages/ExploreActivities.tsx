import React, { useEffect, useState } from 'react';
import { apiClient } from '../api/client';
import { Activity, City } from '../types';
import { Activity as ActIcon, Search, DollarSign, Clock, Tag } from 'lucide-react';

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

  const fetchActivities = async (query = '', cityId = '', categoryId = '') => {
    try {
      const response = await apiClient.get(
        `/activities?q=${query}&city_id=${cityId}&category_id=${categoryId}`
      );
      const mapped = response.data.map((a: any) => ({
        id: a.ActivityId,
        title: a.Title,
        cityId: a.CityId,
        category: a.category?.CategoryName || 'General',
        estimatedCost: Number(a.EstimatedCost),
        durationMinutes: Number(a.DurationMinutes),
        image: a.ImagePath,
        description: a.Description
      }));
      setActivities(mapped);
    } catch (err) {
      console.error(err);
    }
  };

  const fetchMetadata = async () => {
    try {
      const [citiesRes, categoriesRes] = await Promise.all([
        apiClient.get('/destinations'),
        apiClient.get('/activities?metadata=true') // We can fetch categories from the catalog or a direct list endpoint if it exists
      ]);
      
      const mappedCities = citiesRes.data.map((c: any) => ({
        id: c.CityId,
        name: c.CityName,
        country: c.country?.CountryName || 'Unknown Country'
      }));
      setCities(mappedCities);

      // Fetch categories list - fallback if it doesn't load.
      // Since we know the master activity categories seed has 5 predefined ones, let's load or hardcode as fallback:
      try {
        // Let's assume we can fetch categories or default list
        // Predefined: Sightseeing & Landmarks, Food & Dining, Arts & Culture, Outdoor & Adventure, Shopping & Leisure
        setCategories([
          { CategoryId: 'cat-act-001', CategoryName: 'Sightseeing & Landmarks' },
          { CategoryId: 'cat-act-002', CategoryName: 'Food & Dining' },
          { CategoryId: 'cat-act-003', CategoryName: 'Arts & Culture' },
          { CategoryId: 'cat-act-004', CategoryName: 'Outdoor & Adventure' },
          { CategoryId: 'cat-act-005', CategoryName: 'Shopping & Leisure' }
        ]);
      } catch (e) {
        console.error(e);
      }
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

  const handleFilter = (e: React.FormEvent) => {
    e.preventDefault();
    fetchActivities(search, selectedCityId, selectedCategoryId);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      <div>
        <h1 className="gradient-text" style={{ fontSize: '2rem', marginBottom: '0.25rem' }}>Explore Activities</h1>
        <p style={{ color: 'var(--text-muted)' }}>Discover sightseeing points, food walks, and museum tickets</p>
      </div>

      {/* Filter and Search Bar */}
      <form onSubmit={handleFilter} style={{ 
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
            placeholder="Text search title..." 
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>

        <div style={{ flex: 1, minWidth: '150px' }}>
          <select className="form-select" value={selectedCityId} onChange={e => setSelectedCityId(e.target.value)}>
            <option value="">-- all cities --</option>
            {cities.map(c => (
              <option key={c.id} value={c.id}>{c.name}</option>
            ))}
          </select>
        </div>

        <div style={{ flex: 1, minWidth: '150px' }}>
          <select className="form-select" value={selectedCategoryId} onChange={e => setSelectedCategoryId(e.target.value)}>
            <option value="">-- all categories --</option>
            {categories.map(c => (
              <option key={c.CategoryId} value={c.CategoryId}>{c.CategoryName}</option>
            ))}
          </select>
        </div>

        <button type="submit" className="btn btn-primary" style={{ padding: '0.75rem 1.5rem' }}>Apply Filters</button>
      </form>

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
            <div key={act.id} className="glass-card" style={{ padding: '0', overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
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
                    <DollarSign size={12} />
                    <span>{act.estimatedCost.toFixed(2)}</span>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
