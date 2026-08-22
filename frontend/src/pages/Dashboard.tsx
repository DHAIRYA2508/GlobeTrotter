import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { apiClient } from '../api/client';
import { Trip, City } from '../types';
import { useAuth } from '../context/AuthContext';
import { Calendar, Plus, Compass, ArrowRight, MapPin, DollarSign } from 'lucide-react';

export default function Dashboard() {
  const { user } = useAuth();
  const [trips, setTrips] = useState<Trip[]>([]);
  const [popularCities, setPopularCities] = useState<City[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [tripsRes, citiesRes] = await Promise.all([
          apiClient.get('/trips'),
          apiClient.get('/destinations/popular?limit=4')
        ]);
        
        // Map backend responses to frontend types
        const tripsData = tripsRes.data.map((t: any) => ({
          id: t.TripId,
          title: t.Title,
          description: t.Description,
          startDate: t.StartDate,
          endDate: t.EndDate,
          budget: Number(t.Budget),
          currency: t.Currency,
          status: t.Status,
          coverImage: t.CoverImagePath
        }));

        const citiesData = citiesRes.data.map((c: any) => ({
          id: c.CityId,
          name: c.CityName,
          country: c.country?.CountryName || 'Unknown Country',
          description: c.Description,
          heroImage: c.HeroImagePath
        }));

        setTrips(tripsData);
        setPopularCities(citiesData);
      } catch (err) {
        console.error('Error fetching dashboard data:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const getGreeting = () => {
    const hr = new Date().getHours();
    if (hr < 12) return 'Good Morning';
    if (hr < 17) return 'Good Afternoon';
    return 'Good Evening';
  };

  if (loading) {
    return (
      <div style={{ display: 'flex', minHeight: '80vh', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading dashboard...</p>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2.5rem' }}>
      {/* Welcome Banner */}
      <div className="glass-card" style={{ 
        padding: '2.5rem', 
        backgroundImage: 'linear-gradient(135deg, rgba(59, 130, 246, 0.2) 0%, transparent 100%)',
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        flexWrap: 'wrap',
        gap: '1.5rem'
      }}>
        <div>
          <h1 style={{ fontSize: '2.25rem', marginBottom: '0.5rem' }} className="gradient-text">
            {getGreeting()}, {user?.firstName || user?.username}
          </h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '1.05rem' }}>
            Where is your next adventure taking you?
          </p>
        </div>
        <Link to="/trips/new" className="btn btn-primary" style={{ padding: '0.85rem 1.75rem' }}>
          <Plus size={20} />
          <span>Plan a New Trip</span>
        </Link>
      </div>

      {/* Trips Overview */}
      <div>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
          <h2>My Active Itineraries</h2>
          <Link to="/trips" style={{ color: 'var(--primary)', fontWeight: 600, display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
            <span>View All</span>
            <ArrowRight size={16} />
          </Link>
        </div>

        {trips.length === 0 ? (
          <div className="glass-card" style={{ textAlign: 'center', padding: '3.5rem 2rem' }}>
            <Compass size={48} style={{ color: 'var(--text-muted)', marginBottom: '1rem' }} />
            <h3 style={{ marginBottom: '0.5rem' }}>No trips planned yet</h3>
            <p style={{ color: 'var(--text-muted)', marginBottom: '1.5rem', fontSize: '0.9rem' }}>
              Create your first multi-city trip plan, assign dates, and map stopovers!
            </p>
            <Link to="/trips/new" className="btn btn-secondary">
              <Plus size={16} />
              <span>Create First Trip</span>
            </Link>
          </div>
        ) : (
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))', gap: '1.5rem' }}>
            {trips.slice(0, 3).map((trip) => (
              <div key={trip.id} className="glass-card" style={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
                {trip.coverImage && (
                  <img 
                    src={trip.coverImage} 
                    alt={trip.title} 
                    style={{ width: '100%', height: '160px', objectFit: 'cover', borderRadius: '8px', marginBottom: '1rem' }} 
                  />
                )}
                <h3 style={{ fontSize: '1.25rem', marginBottom: '0.5rem' }}>{trip.title}</h3>
                <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem', marginBottom: '1rem', flex: 1 }}>
                  {trip.description || 'No description provided.'}
                </p>
                
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: '0.85rem', color: 'var(--text-muted)', borderTop: '1px solid var(--border-color)', paddingTop: '1rem', marginTop: '1rem' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                    <Calendar size={14} />
                    <span>{new Date(trip.startDate).toLocaleDateString()}</span>
                  </div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                    <DollarSign size={14} />
                    <span>Budget: {trip.currency} {trip.budget}</span>
                  </div>
                </div>

                <Link 
                  to={`/trips/${trip.id}`} 
                  className="btn btn-secondary" 
                  style={{ width: '100%', marginTop: '1rem', justifyContent: 'center' }}
                >
                  <span>Build & Edit Trip</span>
                </Link>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Popular Cities Catalog */}
      <div>
        <h2 style={{ marginBottom: '1.5rem' }}>Popular Destinations</h2>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(260px, 1fr))', gap: '1.5rem' }}>
          {popularCities.map((city) => (
            <div key={city.id} className="glass-card" style={{ padding: '0', overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
              <img 
                src={city.heroImage || 'https://images.unsplash.com/photo-1469854523086-cc02fe5d8800'} 
                alt={city.name} 
                style={{ width: '100%', height: '150px', objectFit: 'cover' }} 
              />
              <div style={{ padding: '1.25rem', flex: 1, display: 'flex', flexDirection: 'column' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem', marginBottom: '0.25rem' }}>
                  <MapPin size={14} className="text-primary" />
                  <h3 style={{ fontSize: '1.1rem', margin: '0' }}>{city.name}</h3>
                </div>
                <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.05em', marginBottom: '0.75rem' }}>
                  {city.country}
                </div>
                <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem', flex: 1, marginBottom: '1rem' }}>
                  {city.description}
                </p>
                <Link to="/search/cities" className="btn btn-secondary" style={{ width: '100%', justifyContent: 'center', fontSize: '0.8rem', padding: '0.5rem' }}>
                  Explore City
                </Link>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
