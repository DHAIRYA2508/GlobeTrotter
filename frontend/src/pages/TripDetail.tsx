import React, { useEffect, useState } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { apiClient } from '../api/client';
import { useToast } from '../context/ToastContext';
import { Trip, City } from '../types';
import { 
  Calendar, MapPin, Plus, Trash2, ArrowUp, ArrowDown, 
  Hotel, Plane, DollarSign, ListOrdered, Share2, Globe, Lock
} from 'lucide-react';

interface StopResponse {
  StopId: string;
  CityId: string;
  StartDate: string;
  EndDate: string;
  SortOrder: number;
  Notes: string;
  city?: {
    CityName: string;
    Region: string;
  };
  accommodations?: any[];
}

export default function TripDetail() {
  const toast = useToast();
  const { tripId } = useParams<{ tripId: string }>();
  const navigate = useNavigate();
  const [trip, setTrip] = useState<Trip | null>(null);
  const [stops, setStops] = useState<StopResponse[]>([]);
  const [cities, setCities] = useState<City[]>([]);
  const [loading, setLoading] = useState(true);

  // Forms states
  const [selectedCityId, setSelectedCityId] = useState('');
  const [stopStartDate, setStopStartDate] = useState('');
  const [stopEndDate, setStopEndDate] = useState('');
  const [stopNotes, setStopNotes] = useState('');
  const [stopError, setStopError] = useState<string | null>(null);

  // Accommodations forms
  const [activeStopAccId, setActiveStopAccId] = useState<string | null>(null);
  const [hotelName, setHotelName] = useState('');
  const [checkIn, setCheckIn] = useState('');
  const [checkOut, setCheckOut] = useState('');
  const [hotelCost, setHotelCost] = useState('0.00');

  // Travel forms
  const [activeStopTravelId, setActiveStopTravelId] = useState<string | null>(null);
  const [arrStopId, setArrStopId] = useState('');
  const [transportType, setTransportType] = useState('Flight');
  const [depTime, setDepTime] = useState('');
  const [arrTime, setArrTime] = useState('');
  const [travelCost, setTravelCost] = useState('0.00');

  const fetchData = async () => {
    try {
      const [tripRes, citiesRes] = await Promise.all([
        apiClient.get(`/trips/${tripId}`),
        apiClient.get('/destinations')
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
        visibility: t.Visibility,
        shareToken: t.ShareToken
      });

      // Backend returns stops inside the trip response or via `/stops`
      setStops(t.stops || []);

      const mappedCities = citiesRes.data.map((c: any) => ({
        id: c.CityId,
        name: c.CityName,
        country: c.country?.CountryName || 'Unknown Country'
      }));
      setCities(mappedCities);
    } catch (err) {
      console.error(err);
      navigate('/dashboard');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, [tripId]);

  const handleAddStop = async (e: React.FormEvent) => {
    e.preventDefault();
    setStopError(null);

    if (!selectedCityId || !stopStartDate || !stopEndDate) {
      setStopError('Please fill in all fields.');
      return;
    }

    try {
      await apiClient.post(`/trips/${tripId}/stops`, {
        CityId: selectedCityId,
        StartDate: stopStartDate,
        EndDate: stopEndDate,
        SortOrder: stops.length + 1,
        Notes: stopNotes || null
      });

      // Reset
      setSelectedCityId('');
      setStopStartDate('');
      setStopEndDate('');
      setStopNotes('');
      fetchData();
    } catch (err: any) {
      setStopError(err.response?.data?.detail || 'Failed to add stop.');
    }
  };

  const handleDeleteStop = async (stopId: string) => {
    if (!window.confirm('Delete this stop and all of its scheduled days and items?')) return;
    try {
      await apiClient.delete(`/trips/${tripId}/stops/${stopId}`);
      fetchData();
    } catch (err) {
      console.error(err);
    }
  };

  const handleMoveStop = async (index: number, direction: 'up' | 'down') => {
    if (direction === 'up' && index === 0) return;
    if (direction === 'down' && index === stops.length - 1) return;

    const targetIndex = direction === 'up' ? index - 1 : index + 1;
    const reorderedStops = [...stops];
    
    // Swap SortOrder
    const temp = reorderedStops[index].SortOrder;
    reorderedStops[index].SortOrder = reorderedStops[targetIndex].SortOrder;
    reorderedStops[targetIndex].SortOrder = temp;

    const payload = reorderedStops.map(s => ({
      StopId: s.StopId,
      SortOrder: s.SortOrder
    }));

    try {
      await apiClient.put(`/trips/${tripId}/stops/reorder`, payload);
      fetchData();
    } catch (err) {
      console.error(err);
    }
  };

  const handleAddAccommodation = async (stopId: string) => {
    try {
      await apiClient.post(`/trips/${tripId}/stops/${stopId}/accommodations`, {
        HotelName: hotelName,
        CheckInDate: checkIn,
        CheckOutDate: checkOut,
        Cost: parseFloat(hotelCost) || 0.0,
        Currency: trip?.currency || 'USD',
        Status: 'Confirmed'
      });
      setHotelName('');
      setCheckIn('');
      setCheckOut('');
      setHotelCost('0.00');
      setActiveStopAccId(null);
      fetchData();
    } catch (err) {
      toast.error('Failed to add hotel reservation.');
    }
  };

  const handleAddTravel = async (stopId: string) => {
    try {
      await apiClient.post(`/trips/${tripId}/stops/${stopId}/travel`, {
        ArrivalStopId: arrStopId,
        TransportType: transportType,
        DepartureTime: depTime,
        ArrivalTime: arrTime,
        Cost: parseFloat(travelCost) || 0.0,
        Currency: trip?.currency || 'USD'
      });
      setArrStopId('');
      setDepTime('');
      setArrTime('');
      setTravelCost('0.00');
      setActiveStopTravelId(null);
      fetchData();
    } catch (err) {
      toast.error('Failed to log transport details.');
    }
  };

  if (loading || !trip) {
    return (
      <div style={{ display: 'flex', minHeight: '80vh', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading itinerary details...</p>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      {/* Trip Header banner */}
      <div className="glass-card" style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1.5rem' }}>
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.5rem' }}>
            {trip?.visibility === 'Public' ? (
              <Globe size={16} className="text-primary" />
            ) : (
              <Lock size={16} style={{ color: 'var(--text-muted)' }} />
            )}
            <span style={{ fontSize: '0.8rem', color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
              {trip?.visibility} TRIP
            </span>
          </div>
          <h1 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>{trip?.title}</h1>
          <p style={{ color: 'var(--text-muted)' }}>{trip?.description || 'Add a description to summarize your journey details.'}</p>
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: '0.5rem' }}>
          <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
            <span style={{ fontSize: '1.5rem', fontWeight: 'bold' }}>{trip?.currency} {trip?.budget}</span>
            <span style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>Allocated</span>
          </div>
          {trip?.visibility === 'Public' && (
            <Link 
              to={`/public/trips/${trip?.id}`} 
              className="btn btn-secondary" 
              style={{ fontSize: '0.8rem', padding: '0.4rem 0.8rem', display: 'inline-flex', alignItems: 'center', gap: '0.25rem' }}
            >
              <Share2 size={12} />
              <span>Open Share link</span>
            </Link>
          )}
        </div>
      </div>

      {/* Sub Navigation */}
      <div style={{ display: 'flex', borderBottom: '1px solid var(--border-color)', gap: '1.5rem', paddingBottom: '0.5rem' }}>
        <Link to={`/trips/${tripId}`} style={{ fontWeight: 'bold', color: 'var(--primary)', borderBottom: '2px solid var(--primary)', paddingBottom: '0.5rem' }}>
          Stop Stops
        </Link>
        <Link to={`/trips/${tripId}/itinerary`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Day Scheduler
        </Link>
        <Link to={`/trips/${tripId}/budget`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Budget Breakdown
        </Link>
        <Link to={`/trips/${tripId}/calendar`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Calendar / Timeline
        </Link>
      </div>

      <div className="responsive-grid-2col" style={{ display: 'grid', gridTemplateColumns: '1.5fr 1fr', gap: '2rem', alignItems: 'start' }}>
        {/* Stops Timeline */}
        <div>
          <h2>Stops & Connection Route</h2>
          {stops.length === 0 ? (
            <div className="glass-card" style={{ textAlign: 'center', padding: '4rem 2rem', borderStyle: 'dashed' }}>
              <MapPin size={36} style={{ color: 'var(--text-muted)', marginBottom: '0.75rem' }} />
              <h3>Your connection map is empty</h3>
              <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>
                Add your starting city stopover to begin mapping travel days!
              </p>
            </div>
          ) : (
            <div className="timeline">
              {stops.map((stop, index) => (
                <div key={stop.StopId} className="timeline-item">
                  <div className="timeline-badge" />
                  <div className="glass-card" style={{ marginLeft: '0.5rem' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.75rem' }}>
                      <div>
                        <h3 style={{ margin: '0', fontSize: '1.15rem' }}>{stop.city?.CityName}</h3>
                        <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase' }}>
                          Stop {index + 1} • {new Date(stop.StartDate).toLocaleDateString()} - {new Date(stop.EndDate).toLocaleDateString()}
                        </span>
                      </div>
                      
                      {/* Controls */}
                      <div style={{ display: 'flex', gap: '0.25rem' }}>
                        <button onClick={() => handleMoveStop(index, 'up')} disabled={index === 0} className="btn btn-secondary" style={{ padding: '0.25rem' }} title="Move Up">
                          <ArrowUp size={14} />
                        </button>
                        <button onClick={() => handleMoveStop(index, 'down')} disabled={index === stops.length - 1} className="btn btn-secondary" style={{ padding: '0.25rem' }} title="Move Down">
                          <ArrowDown size={14} />
                        </button>
                        <button onClick={() => handleDeleteStop(stop.StopId)} className="btn btn-danger" style={{ padding: '0.25rem' }} title="Remove Stop">
                          <Trash2 size={14} />
                        </button>
                      </div>
                    </div>

                    <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem', marginBottom: '1rem' }}>
                      {stop.Notes || 'No custom notes logged.'}
                    </p>

                    {/* Logged Accommodations List */}
                    {stop.accommodations && stop.accommodations.length > 0 && (
                      <div style={{ marginBottom: '1rem', display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                        {stop.accommodations.map((acc: any) => (
                          <div key={acc.AccommodationId || acc.HotelName} style={{ padding: '0.6rem 0.8rem', backgroundColor: 'rgba(255,255,255,0.06)', border: '1px solid var(--border-color)', borderRadius: '6px', fontSize: '0.85rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                              <Hotel size={14} className="text-primary" />
                              <span style={{ fontWeight: 600 }}>{acc.HotelName}</span>
                              {acc.CheckInDate && acc.CheckOutDate && (
                                <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                                  ({new Date(acc.CheckInDate).toLocaleDateString()} - {new Date(acc.CheckOutDate).toLocaleDateString()})
                                </span>
                              )}
                            </div>
                            <span style={{ fontWeight: 600, color: 'var(--primary)' }}>
                              {acc.Currency || trip.currency} {Number(acc.Cost || 0).toFixed(2)}
                            </span>
                          </div>
                        ))}
                      </div>
                    )}

                    {/* Accommodation & Travel items */}
                    <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', marginTop: '1rem' }}>
                      <button 
                        onClick={() => {
                          setActiveStopAccId(activeStopAccId === stop.StopId ? null : stop.StopId);
                          setActiveStopTravelId(null);
                        }} 
                        className="btn btn-secondary" 
                        style={{ fontSize: '0.75rem', padding: '0.4rem 0.75rem' }}
                      >
                        <Hotel size={12} />
                        <span>Log Hotel</span>
                      </button>
                      
                      {index < stops.length - 1 && (
                        <button 
                          onClick={() => {
                            setActiveStopTravelId(activeStopTravelId === stop.StopId ? null : stop.StopId);
                            setActiveStopAccId(null);
                            setArrStopId(stops[index+1].StopId);
                          }} 
                          className="btn btn-secondary" 
                          style={{ fontSize: '0.75rem', padding: '0.4rem 0.75rem' }}
                        >
                          <Plane size={12} />
                          <span>Log Transport</span>
                        </button>
                      )}
                    </div>

                    {/* Accommodation Form Panel */}
                    {activeStopAccId === stop.StopId && (
                      <div className="glass-card" style={{ marginTop: '1rem', backgroundColor: 'rgba(0,0,0,0.2)' }}>
                        <h4 style={{ fontSize: '0.9rem', marginBottom: '0.75rem' }}>Log Accommodation Details</h4>
                        <div className="form-group">
                          <label className="form-label">Hotel Name</label>
                          <input type="text" className="form-input" value={hotelName} onChange={e => setHotelName(e.target.value)} placeholder="e.g. Ritz-Carlton" />
                        </div>
                        <div style={{ display: 'flex', gap: '0.5rem' }}>
                          <div className="form-group" style={{ flex: 1 }}>
                            <label className="form-label">Check In</label>
                            <input type="date" className="form-input" value={checkIn} onChange={e => setCheckIn(e.target.value)} />
                          </div>
                          <div className="form-group" style={{ flex: 1 }}>
                            <label className="form-label">Check Out</label>
                            <input type="date" className="form-input" value={checkOut} onChange={e => setCheckOut(e.target.value)} />
                          </div>
                        </div>
                        <div className="form-group">
                          <label className="form-label">Cost ({trip.currency})</label>
                          <input type="number" step="0.01" className="form-input" value={hotelCost} onChange={e => setHotelCost(e.target.value)} />
                        </div>
                        <div style={{ display: 'flex', gap: '0.5rem', marginTop: '1rem' }}>
                          <button onClick={() => handleAddAccommodation(stop.StopId)} className="btn btn-primary" style={{ fontSize: '0.8rem', padding: '0.5rem 1rem' }}>Save Hotel</button>
                          <button onClick={() => setActiveStopAccId(null)} className="btn btn-secondary" style={{ fontSize: '0.8rem', padding: '0.5rem 1rem' }}>Cancel</button>
                        </div>
                      </div>
                    )}

                    {/* Travel Form Panel */}
                    {activeStopTravelId === stop.StopId && (
                      <div className="glass-card" style={{ marginTop: '1rem', backgroundColor: 'rgba(0,0,0,0.2)' }}>
                        <h4 style={{ fontSize: '0.9rem', marginBottom: '0.75rem' }}>Log Inter-Stop Transport</h4>
                        <div style={{ display: 'flex', gap: '0.5rem' }}>
                          <div className="form-group" style={{ flex: 1 }}>
                            <label className="form-label">Destination Stop</label>
                            <select className="form-select" value={arrStopId} onChange={e => setArrStopId(e.target.value)}>
                              {stops.slice(index+1).map(s => (
                                <option key={s.StopId} value={s.StopId}>{s.city?.CityName}</option>
                              ))}
                            </select>
                          </div>
                          <div className="form-group" style={{ flex: 1 }}>
                            <label className="form-label">Transport Type</label>
                            <select className="form-select" value={transportType} onChange={e => setTransportType(e.target.value)}>
                              <option value="Flight">Flight ✈️</option>
                              <option value="Train">Train 🚆</option>
                              <option value="Bus">Bus 🚌</option>
                              <option value="Car">Rental Car 🚗</option>
                              <option value="Ferry">Ferry 🛳️</option>
                            </select>
                          </div>
                        </div>
                        <div style={{ display: 'flex', gap: '0.5rem' }}>
                          <div className="form-group" style={{ flex: 1 }}>
                            <label className="form-label">Departure DateTime</label>
                            <input type="datetime-local" className="form-input" value={depTime} onChange={e => setDepTime(e.target.value)} />
                          </div>
                          <div className="form-group" style={{ flex: 1 }}>
                            <label className="form-label">Arrival DateTime</label>
                            <input type="datetime-local" className="form-input" value={arrTime} onChange={e => setArrTime(e.target.value)} />
                          </div>
                        </div>
                        <div className="form-group">
                          <label className="form-label">Cost ({trip.currency})</label>
                          <input type="number" step="0.01" className="form-input" value={travelCost} onChange={e => setTravelCost(e.target.value)} />
                        </div>
                        <div style={{ display: 'flex', gap: '0.5rem', marginTop: '1rem' }}>
                          <button onClick={() => handleAddTravel(stop.StopId)} className="btn btn-primary" style={{ fontSize: '0.8rem', padding: '0.5rem 1rem' }}>Save Transport</button>
                          <button onClick={() => setActiveStopTravelId(null)} className="btn btn-secondary" style={{ fontSize: '0.8rem', padding: '0.5rem 1rem' }}>Cancel</button>
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Add Stop Form Panel */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.25rem', marginBottom: '1.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Plus size={20} className="text-primary" />
            <span>Add Stopover City</span>
          </h2>

          {stopError && (
            <div style={{ backgroundColor: 'rgba(239,68,68,0.1)', border: '1px solid var(--danger)', padding: '0.75rem', borderRadius: '8px', color: 'var(--danger)', fontSize: '0.8rem', marginBottom: '1rem' }}>
              {stopError}
            </div>
          )}

          <form onSubmit={handleAddStop}>
            <div className="form-group">
              <label className="form-label">Target City</label>
              <select 
                className="form-select" 
                required
                value={selectedCityId}
                onChange={e => setSelectedCityId(e.target.value)}
              >
                <option value="">-- select a city --</option>
                {cities.map(c => (
                  <option key={c.id} value={c.id}>{c.name} ({c.country})</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label className="form-label">Arrival Date</label>
              <input type="date" className="form-input" required value={stopStartDate} onChange={e => setStopStartDate(e.target.value)} />
            </div>

            <div className="form-group">
              <label className="form-label">Departure Date</label>
              <input type="date" className="form-input" required value={stopEndDate} onChange={e => setStopEndDate(e.target.value)} />
            </div>

            <div className="form-group">
              <label className="form-label">Stopover Notes</label>
              <textarea className="form-input" style={{ minHeight: '60px' }} value={stopNotes} onChange={e => setStopNotes(e.target.value)} placeholder="e.g. Visit museum first day, flight connection point" />
            </div>

            <button type="submit" className="btn btn-primary" style={{ width: '100%', marginTop: '1rem' }}>
              Add Stop
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}
