import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { apiClient } from '../api/client';
import { useToast } from '../context/ToastContext';
import { Trip, Activity } from '../types';
import { 
  Calendar, Clock, Plus, Trash2, Tag, CheckCircle, 
  MapPin, Clipboard, AlertCircle
} from 'lucide-react';

interface ItineraryDayResponse {
  DayId: string;
  StopId: string;
  DayNumber: number;
  Date: string;
  Title: string;
  Notes: string;
  items: any[];
}

export default function ItineraryBuilder() {
  const toast = useToast();
  const { tripId } = useParams<{ tripId: string }>();
  const [trip, setTrip] = useState<Trip | null>(null);
  const [days, setDays] = useState<ItineraryDayResponse[]>([]);
  const [activitiesCatalog, setActivitiesCatalog] = useState<Activity[]>([]);
  const [loading, setLoading] = useState(true);

  // Forms states
  const [activeDayAddId, setActiveDayAddId] = useState<string | null>(null);
  const [selectedActivityId, setSelectedActivityId] = useState('');
  const [customTitle, setCustomTitle] = useState('');
  const [startTime, setStartTime] = useState('');
  const [duration, setDuration] = useState('60');
  const [cost, setCost] = useState('0.00');
  const [notes, setNotes] = useState('');

  // Add Day Form
  const [activeStopDayId, setActiveStopDayId] = useState<string | null>(null);
  const [newDayNum, setNewDayNum] = useState(1);
  const [newDayDate, setNewDayDate] = useState('');
  const [newDayTitle, setNewDayTitle] = useState('');

  const fetchData = async () => {
    try {
      const [tripRes, activitiesRes] = await Promise.all([
        apiClient.get(`/trips/${tripId}`),
        apiClient.get('/activities')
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
        coverImage: t.CoverImagePath,
        visibility: t.Visibility
      });

      // Fetch day-by-day itineraries
      const itRes = await apiClient.get(`/itinerary/trips/${tripId}`);
      setDays(itRes.data || []);

      const catalog = activitiesRes.data.map((a: any) => ({
        id: a.ActivityId,
        title: a.Title,
        cityId: a.CityId,
        category: a.category?.CategoryName || 'General',
        estimatedCost: Number(a.EstimatedCost),
        durationMinutes: Number(a.DurationMinutes)
      }));
      setActivitiesCatalog(catalog);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, [tripId]);

  const handleAddDay = async (stopId: string) => {
    try {
      await apiClient.post(`/itinerary/stops/${stopId}/days?trip_id=${tripId}`, {
        DayNumber: newDayNum,
        Date: newDayDate,
        Title: newDayTitle || null
      });
      setNewDayNum(newDayNum + 1);
      setNewDayDate('');
      setNewDayTitle('');
      setActiveStopDayId(null);
      fetchData();
    } catch (err: any) {
      toast.error(err.response?.data?.detail || 'Failed to create day schedule.');
    }
  };

  const handleAddItem = async (dayId: string) => {
    try {
      // Find selected activity details if any
      let finalTitle = customTitle;
      let finalCost = parseFloat(cost) || 0.0;
      let finalDuration = parseInt(duration) || 60;

      if (selectedActivityId) {
        const act = activitiesCatalog.find(a => a.id === selectedActivityId);
        if (act) {
          finalTitle = act.title;
          finalCost = act.estimatedCost;
          finalDuration = act.durationMinutes;
        }
      }

      if (!finalTitle) {
        toast.error('Please select an activity or provide a custom title.');
        return;
      }

      await apiClient.post(`/itinerary/days/${dayId}/items?trip_id=${tripId}`, {
        MasterActivityId: selectedActivityId || null,
        CustomTitle: finalTitle,
        Notes: notes || null,
        StartTime: startTime ? `${startTime}:00` : null,
        DurationMinutes: finalDuration,
        EstimatedCost: finalCost,
        ActualCost: finalCost,
        Currency: trip?.currency || 'USD',
        SequenceOrder: 1,
        Status: 'Planned'
      });

      // Clear states
      setSelectedActivityId('');
      setCustomTitle('');
      setStartTime('');
      setDuration('60');
      setCost('0.00');
      setNotes('');
      setActiveDayAddId(null);
      fetchData();
    } catch (err: any) {
      toast.error(err.response?.data?.detail || 'Failed to add activity.');
    }
  };

  const handleDeleteItem = async (itemId: string) => {
    if (!window.confirm('Delete this scheduled activity from day?')) return;
    try {
      await apiClient.delete(`/itinerary/items/${itemId}?trip_id=${tripId}`);
      fetchData();
    } catch (err) {
      console.error(err);
    }
  };

  if (loading || !trip) {
    return (
      <div style={{ display: 'flex', minHeight: '80vh', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading planner...</p>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      {/* Header Banner */}
      <div className="glass-card">
        <h1 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>{trip.title}</h1>
        <p style={{ color: 'var(--text-muted)' }}>Build and plan activities for each travel stop</p>
      </div>

      {/* Sub Navigation */}
      <div style={{ display: 'flex', borderBottom: '1px solid var(--border-color)', gap: '1.5rem', paddingBottom: '0.5rem' }}>
        <Link to={`/trips/${tripId}`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Stop Stops
        </Link>
        <Link to={`/trips/${tripId}/itinerary`} style={{ fontWeight: 'bold', color: 'var(--primary)', borderBottom: '2px solid var(--primary)', paddingBottom: '0.5rem' }}>
          Day Scheduler
        </Link>
        <Link to={`/trips/${tripId}/budget`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Budget Breakdown
        </Link>
        <Link to={`/trips/${tripId}/calendar`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Calendar / Timeline
        </Link>
      </div>

      {/* Main Days Grid */}
      <div className="responsive-grid-2col" style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: '2rem', alignItems: 'start' }}>
        
        {/* Days List */}
        <div>
          <h2>Daily Schedules</h2>
          {days.length === 0 ? (
            <div className="glass-card" style={{ textAlign: 'center', padding: '4rem 2rem', borderStyle: 'dashed' }}>
              <Calendar size={36} style={{ color: 'var(--text-muted)', marginBottom: '0.75rem' }} />
              <h3>No itinerary days registered</h3>
              <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>
                Create a day plan for your stops on the right pane.
              </p>
            </div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
              {days.map((day) => (
                <div key={day.DayId} className="glass-card">
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--border-color)', paddingBottom: '0.75rem', marginBottom: '1rem' }}>
                    <div>
                      <h3 style={{ margin: 0, fontSize: '1.15rem' }}>
                        Day {day.DayNumber}: {day.Title || 'Exploration'}
                      </h3>
                      <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                        {new Date(day.Date).toLocaleDateString()}
                      </span>
                    </div>

                    <button 
                      onClick={() => setActiveDayAddId(activeDayAddId === day.DayId ? null : day.DayId)}
                      className="btn btn-secondary"
                      style={{ fontSize: '0.75rem', padding: '0.4rem 0.85rem' }}
                    >
                      <Plus size={12} />
                      <span>Add Activity</span>
                    </button>
                  </div>

                  {/* Logged items */}
                  {day.items.length === 0 ? (
                    <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem', fontStyle: 'italic', padding: '0.5rem 0' }}>
                      No activities planned for this day. Click Add Activity to schedule events.
                    </p>
                  ) : (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                      {day.items.map((item) => (
                        <div key={item.ItemId} style={{ 
                          display: 'flex', 
                          justifyContent: 'space-between', 
                          alignItems: 'center', 
                          backgroundColor: 'rgba(255,255,255,0.02)',
                          border: '1px solid var(--border-color)',
                          padding: '0.75rem 1rem',
                          borderRadius: '8px'
                        }}>
                          <div>
                            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                              <CheckCircle size={14} className="text-primary" />
                              <span style={{ fontWeight: 600, fontSize: '0.95rem' }}>{item.CustomTitle}</span>
                            </div>
                            <div style={{ display: 'flex', gap: '1rem', marginTop: '0.25rem', fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                              {item.StartTime && (
                                <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                                  <Clock size={12} />
                                  <span>{item.StartTime}</span>
                                </div>
                              )}
                              <div>Duration: {item.DurationMinutes} min</div>
                              <div>Cost: {item.Currency} {item.EstimatedCost}</div>
                            </div>
                          </div>
                          
                          <button 
                            onClick={() => handleDeleteItem(item.ItemId)}
                            style={{ background: 'none', border: 'none', color: 'var(--danger)', cursor: 'pointer' }}
                          >
                            <Trash2 size={16} />
                          </button>
                        </div>
                      ))}
                    </div>
                  )}

                  {/* Add Activity Panel */}
                  {activeDayAddId === day.DayId && (
                    <div className="glass-card" style={{ marginTop: '1.25rem', backgroundColor: 'rgba(0,0,0,0.2)' }}>
                      <h4 style={{ fontSize: '0.95rem', marginBottom: '1rem' }}>Log Activity Schedule</h4>
                      
                      <div className="form-group">
                        <label className="form-label">Catalog Activity</label>
                        <select className="form-select" value={selectedActivityId} onChange={e => setSelectedActivityId(e.target.value)}>
                          <option value="">-- select from catalog or type custom title below --</option>
                          {activitiesCatalog.map(a => (
                            <option key={a.id} value={a.id}>{a.title} ({a.category} - {a.estimatedCost} USD)</option>
                          ))}
                        </select>
                      </div>

                      {!selectedActivityId && (
                        <div className="form-group">
                          <label className="form-label">Custom Activity Title</label>
                          <input type="text" className="form-input" value={customTitle} onChange={e => setCustomTitle(e.target.value)} placeholder="e.g. Dinner by Canal" />
                        </div>
                      )}

                      <div style={{ display: 'flex', gap: '0.5rem' }}>
                        <div className="form-group" style={{ flex: 1 }}>
                          <label className="form-label">Start Time</label>
                          <input type="time" className="form-input" value={startTime} onChange={e => setStartTime(e.target.value)} />
                        </div>
                        <div className="form-group" style={{ flex: 1 }}>
                          <label className="form-label">Duration (min)</label>
                          <input type="number" className="form-input" value={duration} onChange={e => setDuration(e.target.value)} />
                        </div>
                      </div>

                      <div className="form-group">
                        <label className="form-label">Cost ({trip.currency})</label>
                        <input type="number" step="0.01" className="form-input" value={cost} onChange={e => setCost(e.target.value)} />
                      </div>

                      <div className="form-group">
                        <label className="form-label">Notes</label>
                        <textarea className="form-input" style={{ minHeight: '50px' }} value={notes} onChange={e => setNotes(e.target.value)} />
                      </div>

                      <div style={{ display: 'flex', gap: '0.5rem', marginTop: '1rem' }}>
                        <button onClick={() => handleAddItem(day.DayId)} className="btn btn-primary" style={{ fontSize: '0.8rem' }}>Save Activity</button>
                        <button onClick={() => setActiveDayAddId(null)} className="btn btn-secondary" style={{ fontSize: '0.8rem' }}>Cancel</button>
                      </div>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Day Scheduler Panel */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.25rem', marginBottom: '1.5rem' }}>Day Planning</h2>
          {trip?.stops?.length === 0 ? (
            <div style={{ display: 'flex', gap: '0.5rem', color: 'var(--accent)', fontSize: '0.85rem' }}>
              <AlertCircle size={16} />
              <span>You must add at least one stop to plan day itineraries!</span>
            </div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
              {trip?.stops?.map((s: any) => (
                <div key={s.StopId} style={{ borderBottom: '1px solid var(--border-color)', paddingBottom: '1rem' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <h3 style={{ fontSize: '1rem', margin: '0' }}>{s.city?.CityName}</h3>
                    <button 
                      onClick={() => {
                        setActiveStopDayId(activeStopDayId === s.StopId ? null : s.StopId);
                        setNewDayDate(s.StartDate);
                      }}
                      className="btn btn-secondary"
                      style={{ fontSize: '0.7rem', padding: '0.3rem 0.6rem' }}
                    >
                      <Plus size={10} />
                      <span>Add Day</span>
                    </button>
                  </div>

                  {activeStopDayId === s.StopId && (
                    <div className="glass-card" style={{ marginTop: '0.75rem', padding: '1rem', backgroundColor: 'rgba(0,0,0,0.1)' }}>
                      <div className="form-group">
                        <label className="form-label">Day Number</label>
                        <input type="number" className="form-input" value={newDayNum} onChange={e => setNewDayNum(parseInt(e.target.value) || 1)} />
                      </div>
                      <div className="form-group">
                        <label className="form-label">Date</label>
                        <input type="date" className="form-input" value={newDayDate} onChange={e => setNewDayDate(e.target.value)} />
                      </div>
                      <div className="form-group">
                        <label className="form-label">Day Theme</label>
                        <input type="text" className="form-input" value={newDayTitle} onChange={e => setNewDayTitle(e.target.value)} placeholder="e.g. Museum Day" />
                      </div>
                      <div style={{ display: 'flex', gap: '0.5rem', marginTop: '1rem' }}>
                        <button onClick={() => handleAddDay(s.StopId)} className="btn btn-primary" style={{ fontSize: '0.75rem', padding: '0.4rem' }}>Save Day</button>
                        <button onClick={() => setActiveStopDayId(null)} className="btn btn-secondary" style={{ fontSize: '0.75rem', padding: '0.4rem' }}>Cancel</button>
                      </div>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
