import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { apiClient } from '../api/client';
import { Calendar, MapPin, Compass, Clock, CheckCircle } from 'lucide-react';

export default function PublicTrip() {
  const { tripId } = useParams<{ tripId: string }>();
  const [trip, setTrip] = useState<any | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchPublicTrip = async () => {
      try {
        const response = await apiClient.get(`/public/trips/${tripId}`);
        setTrip(response.data);
      } catch (err: any) {
        setError('This trip plan is not public or could not be found.');
      } finally {
        setLoading(false);
      }
    };
    fetchPublicTrip();
  }, [tripId]);

  if (loading) {
    return (
      <div style={{ display: 'flex', minHeight: '100vh', alignItems: 'center', justifyContent: 'center', backgroundColor: 'var(--bg-dark)' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading shared itinerary...</p>
      </div>
    );
  }

  if (error || !trip) {
    return (
      <div style={{ display: 'flex', minHeight: '100vh', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', backgroundColor: 'var(--bg-dark)', padding: '2rem', textAlign: 'center' }}>
        <Compass size={64} style={{ color: 'var(--danger)', marginBottom: '1.5rem' }} />
        <h2 style={{ marginBottom: '0.75rem' }}>Access Denied</h2>
        <p style={{ color: 'var(--text-muted)', marginBottom: '2rem' }}>{error}</p>
        <Link to="/login" className="btn btn-primary">Go to Login</Link>
      </div>
    );
  }

  return (
    <div style={{ minHeight: '100vh', backgroundColor: 'var(--bg-dark)', padding: '3rem 2rem' }}>
      <div style={{ maxWidth: '800px', margin: '0 auto', display: 'flex', flexDirection: 'column', gap: '2.5rem' }}>
        {/* Logo Banner */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', borderBottom: '1px solid var(--border-color)', paddingBottom: '1.5rem' }}>
          <Compass className="text-primary" size={32} />
          <span style={{ fontSize: '1.5rem', fontWeight: 800, textTransform: 'uppercase', letterSpacing: '0.05em' }}>GlobeTrotter Shared</span>
        </div>

        {/* Trip Details Card */}
        <div className="glass-card">
          <h1 style={{ fontSize: '2.25rem', marginBottom: '0.5rem' }} className="gradient-text">{trip.Title}</h1>
          <p style={{ color: 'var(--text-muted)', fontSize: '1.05rem', marginBottom: '1.5rem' }}>
            {trip.Description || 'Shared multi-city travel itinerary.'}
          </p>

          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '2rem', fontSize: '0.9rem', color: 'var(--text-muted)', borderTop: '1px solid var(--border-color)', paddingTop: '1.25rem' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <Calendar size={16} />
              <span>
                {new Date(trip.StartDate).toLocaleDateString()} - {new Date(trip.EndDate).toLocaleDateString()}
              </span>
            </div>
            <div>
              <span>💵 Budget: </span>
              <span style={{ fontWeight: 'bold', color: 'var(--text-main)' }}>{trip.Currency} {Number(trip.Budget).toFixed(2)}</span>
            </div>
          </div>
        </div>

        {/* Stops & Days Timeline */}
        <div>
          <h2 style={{ marginBottom: '1.5rem' }}>Route & Scheduled Activities</h2>
          {trip.stops?.length === 0 ? (
            <p style={{ color: 'var(--text-muted)', fontStyle: 'italic' }}>No stops added to this trip yet.</p>
          ) : (
            <div className="timeline">
              {trip.stops?.map((stop: any, idx: number) => (
                <div key={stop.StopId} className="timeline-item">
                  <div className="timeline-badge" />
                  <div className="glass-card" style={{ marginLeft: '0.5rem' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', borderBottom: '1px solid var(--border-color)', paddingBottom: '0.5rem', marginBottom: '1rem' }}>
                      <div>
                        <h3 style={{ margin: 0, fontSize: '1.2rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                          <MapPin size={16} className="text-primary" />
                          <span>{stop.city?.CityName}</span>
                        </h3>
                        <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                          Stop {idx + 1} • {new Date(stop.StartDate).toLocaleDateString()} - {new Date(stop.EndDate).toLocaleDateString()}
                        </span>
                      </div>
                    </div>

                    <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem', marginBottom: '1.5rem' }}>
                      {stop.Notes || 'No custom notes.'}
                    </p>

                    {/* Day-by-day nested schedule if any */}
                    {stop.itinerary_days?.length > 0 && (
                      <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                        {stop.itinerary_days.map((day: any) => (
                          <div key={day.DayId} style={{ backgroundColor: 'rgba(255,255,255,0.01)', border: '1px solid var(--border-color)', borderRadius: '8px', padding: '1rem' }}>
                            <h4 style={{ fontSize: '0.95rem', marginBottom: '0.75rem' }}>
                              Day {day.DayNumber}: {day.Title || 'Exploration'}
                            </h4>
                            
                            {day.items?.length === 0 ? (
                              <p style={{ color: 'var(--text-muted)', fontSize: '0.8rem', fontStyle: 'italic' }}>No activities planned.</p>
                            ) : (
                              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                                {day.items?.map((item: any) => (
                                  <div key={item.ItemId} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: '0.85rem' }}>
                                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                                      <CheckCircle size={12} className="text-primary" />
                                      <span>{item.CustomTitle}</span>
                                    </div>
                                    <div style={{ display: 'flex', gap: '1rem', color: 'var(--text-muted)' }}>
                                      {item.StartTime && (
                                        <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                                          <Clock size={10} />
                                          <span>{item.StartTime}</span>
                                        </div>
                                      )}
                                      <div>{item.DurationMinutes} min</div>
                                    </div>
                                  </div>
                                ))}
                              </div>
                            )}
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
