import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { apiClient } from '../api/client';
import { useToast } from '../context/ToastContext';
import { Trip } from '../types';
import { Calendar, Plus, Compass, Trash2, Globe, Lock, Info } from 'lucide-react';

export default function TripsList() {
  const toast = useToast();
  const [trips, setTrips] = useState<Trip[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchTrips = async () => {
    try {
      const response = await apiClient.get('/trips');
      const mapped = response.data.map((t: any) => ({
        id: t.TripId,
        title: t.Title,
        description: t.Description,
        startDate: t.StartDate,
        endDate: t.EndDate,
        budget: Number(t.Budget),
        currency: t.Currency,
        status: t.Status,
        coverImage: t.CoverImagePath,
        visibility: t.Visibility
      }));
      setTrips(mapped);
    } catch (err) {
      console.error('Error fetching trips:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTrips();
  }, []);

  const handleDelete = async (tripId: string) => {
    if (!window.confirm('Are you sure you want to delete this trip itinerary? All stop logs, days, and budget details will be permanently removed.')) {
      return;
    }
    try {
      await apiClient.delete(`/trips/${tripId}`);
      setTrips(trips.filter(t => t.id !== tripId));
    } catch (err) {
      console.error('Failed to delete trip:', err);
      toast.error('Failed to delete trip.');
    }
  };

  if (loading) {
    return (
      <div style={{ display: 'flex', minHeight: '80vh', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading trips...</p>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h1 className="gradient-text" style={{ fontSize: '2rem', marginBottom: '0.25rem' }}>My Trip Plans</h1>
          <p style={{ color: 'var(--text-muted)' }}>Manage, edit, and share your multi-city itineraries</p>
        </div>
        <Link to="/trips/new" className="btn btn-primary">
          <Plus size={20} />
          <span>Plan New Trip</span>
        </Link>
      </div>

      {trips.length === 0 ? (
        <div className="glass-card" style={{ textAlign: 'center', padding: '5rem 2rem' }}>
          <Compass size={64} style={{ color: 'var(--text-muted)', marginBottom: '1.5rem' }} />
          <h2 style={{ marginBottom: '0.75rem' }}>Your itinerary list is empty</h2>
          <p style={{ color: 'var(--text-muted)', marginBottom: '2rem', maxWidth: '460px', margin: '0 auto 2rem' }}>
            Get started by mapping your flight connections, stopover destinations, hotel bookings, and category budgets!
          </p>
          <Link to="/trips/new" className="btn btn-primary">
            <Plus size={16} />
            <span>Create Trip Plan</span>
          </Link>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(340px, 1fr))', gap: '1.5rem' }}>
          {trips.map((trip) => (
            <div key={trip.id} className="glass-card" style={{ display: 'flex', flexDirection: 'column', height: '100%', position: 'relative' }}>
              <button 
                onClick={() => handleDelete(trip.id)}
                style={{
                  position: 'absolute',
                  top: '1rem',
                  right: '1rem',
                  background: 'rgba(239, 68, 68, 0.1)',
                  border: 'none',
                  borderRadius: '8px',
                  padding: '0.5rem',
                  color: 'var(--danger)',
                  cursor: 'pointer',
                  zIndex: 2,
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center'
                }}
                title="Delete Trip"
              >
                <Trash2 size={16} />
              </button>

              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.5rem' }}>
                {trip.visibility === 'Public' ? (
                  <span title="Publicly accessible link"><Globe size={14} style={{ color: 'var(--success)' }} /></span>
                ) : (
                  <span title="Private"><Lock size={14} style={{ color: 'var(--text-muted)' }} /></span>
                )}
                <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase', fontWeight: 600 }}>
                  {trip.visibility}
                </span>
              </div>

              {trip.coverImage && (
                <img 
                  src={trip.coverImage} 
                  alt={trip.title} 
                  style={{ width: '100%', height: '165px', objectFit: 'cover', borderRadius: '8px', marginBottom: '1rem' }} 
                />
              )}

              <h2 style={{ fontSize: '1.35rem', marginBottom: '0.5rem', paddingRight: '2.5rem' }}>{trip.title}</h2>
              <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem', marginBottom: '1.5rem', flex: 1 }}>
                {trip.description || 'No description added yet.'}
              </p>

              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem', fontSize: '0.85rem', color: 'var(--text-muted)', borderTop: '1px solid var(--border-color)', paddingTop: '1rem', marginBottom: '1rem' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <Calendar size={14} />
                  <span>
                    {new Date(trip.startDate).toLocaleDateString()} - {new Date(trip.endDate).toLocaleDateString()}
                  </span>
                </div>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <span>💵</span>
                  <span>Budget: {trip.currency} {trip.budget}</span>
                </div>
              </div>

              <div style={{ display: 'flex', gap: '0.75rem' }}>
                <Link 
                  to={`/trips/${trip.id}`} 
                  className="btn btn-primary" 
                  style={{ flex: 1, justifyContent: 'center' }}
                >
                  Edit Stops
                </Link>
                <Link 
                  to={`/trips/${trip.id}/itinerary`} 
                  className="btn btn-secondary" 
                  style={{ flex: 1, justifyContent: 'center' }}
                >
                  Itinerary
                </Link>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
