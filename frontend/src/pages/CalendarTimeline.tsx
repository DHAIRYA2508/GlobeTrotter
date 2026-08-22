import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { apiClient } from '../api/client';
import { Trip } from '../types';
import { Calendar, Clock, MapPin, DollarSign, Activity } from 'lucide-react';

interface CalendarActivity {
  ItemId: string;
  Title: string;
  StartTime: string | null;
  Duration: number;
  Cost: number;
}

interface CalendarDay {
  Date: string;
  City: string;
  Day: number;
  Activities: CalendarActivity[];
}

export default function CalendarTimeline() {
  const { tripId } = useParams<{ tripId: string }>();
  const [trip, setTrip] = useState<Trip | null>(null);
  const [timeline, setTimeline] = useState<CalendarDay[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [tripRes, timelineRes] = await Promise.all([
          apiClient.get(`/trips/${tripId}`),
          apiClient.get(`/calendar/trips/${tripId}`)
        ]);

        const t = tripRes.data;
        setTrip({
          id: t.TripId,
          title: t.Title,
          description: t.Description,
          startDate: t.StartDate,
          endDate: t.EndDate,
          budget: Number(t.Budget),
          currency: t.Currency,
          status: t.Status,
          coverImage: t.CoverImagePath
        });

        setTimeline(timelineRes.data || []);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, [tripId]);

  if (loading || !trip) {
    return (
      <div style={{ display: 'flex', minHeight: '80vh', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading timeline...</p>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      {/* Header Banner */}
      <div className="glass-card">
        <h1 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>{trip.title}</h1>
        <p style={{ color: 'var(--text-muted)' }}>Chronological travel schedule and timeline view</p>
      </div>

      {/* Sub Navigation */}
      <div style={{ display: 'flex', borderBottom: '1px solid var(--border-color)', gap: '1.5rem', paddingBottom: '0.5rem' }}>
        <Link to={`/trips/${tripId}`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Stop Stops
        </Link>
        <Link to={`/trips/${tripId}/itinerary`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Day Scheduler
        </Link>
        <Link to={`/trips/${tripId}/budget`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Budget Breakdown
        </Link>
        <Link to={`/trips/${tripId}/calendar`} style={{ fontWeight: 'bold', color: 'var(--primary)', borderBottom: '2px solid var(--primary)', paddingBottom: '0.5rem' }}>
          Calendar / Timeline
        </Link>
      </div>

      <div>
        <h2>Vertical Trip Timeline</h2>
        
        {timeline.length === 0 ? (
          <div className="glass-card" style={{ textAlign: 'center', padding: '4rem 2rem' }}>
            <Calendar size={36} style={{ color: 'var(--text-muted)', marginBottom: '0.75rem' }} />
            <h3>Your timeline is empty</h3>
            <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>
              Add stopover cities and map itinerary days to visualize your plan.
            </p>
          </div>
        ) : (
          <div className="timeline">
            {timeline.map((day, idx) => (
              <div key={day.Date} className="timeline-item">
                <div className="timeline-badge" />
                <div className="glass-card" style={{ marginLeft: '0.5rem' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', alignItems: 'center', borderBottom: '1px solid var(--border-color)', paddingBottom: '0.75rem', marginBottom: '1rem', gap: '0.5rem' }}>
                    <div>
                      <h3 style={{ margin: 0, fontSize: '1.15rem' }}>Day {day.Day}: Exploration</h3>
                      <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                        {new Date(day.Date).toLocaleDateString(undefined, { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })}
                      </span>
                    </div>
                    
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem', fontSize: '0.85rem', color: 'var(--primary)', fontWeight: 'bold' }}>
                      <MapPin size={14} />
                      <span>{day.City}</span>
                    </div>
                  </div>

                  {day.Activities.length === 0 ? (
                    <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem', fontStyle: 'italic' }}>
                      No activities scheduled for this date.
                    </p>
                  ) : (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                      {day.Activities.map((act) => (
                        <div key={act.ItemId} style={{ 
                          display: 'flex', 
                          justifyContent: 'space-between', 
                          alignItems: 'center',
                          backgroundColor: 'rgba(255,255,255,0.01)',
                          border: '1px solid var(--border-color)',
                          padding: '0.75rem 1rem',
                          borderRadius: '8px',
                          flexWrap: 'wrap',
                          gap: '0.5rem'
                        }}>
                          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                            <div style={{ width: '32px', height: '32px', borderRadius: '50%', backgroundColor: 'rgba(59, 130, 246, 0.1)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                              <Activity size={14} className="text-primary" />
                            </div>
                            <div>
                              <span style={{ fontWeight: 600, fontSize: '0.95rem' }}>{act.Title}</span>
                              <div style={{ display: 'flex', gap: '1rem', marginTop: '0.25rem', fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                                {act.StartTime && (
                                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                                    <Clock size={12} />
                                    <span>{act.StartTime}</span>
                                  </div>
                                )}
                                <div>Duration: {act.Duration} min</div>
                              </div>
                            </div>
                          </div>

                          <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem', fontWeight: 600, fontSize: '0.9rem' }}>
                            <DollarSign size={14} className="text-muted" />
                            <span>{act.Cost.toFixed(2)}</span>
                          </div>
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
  );
}
