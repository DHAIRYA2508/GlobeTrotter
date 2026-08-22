import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { apiClient } from '../api/client';
import { ArrowLeft, Compass } from 'lucide-react';

export default function TripCreate() {
  const navigate = useNavigate();
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [startDate, setStartDate] = useState('');
  const [endDate, setEndDate] = useState('');
  const [budget, setBudget] = useState('0.00');
  const [currency, setCurrency] = useState('USD');
  const [visibility, setVisibility] = useState('Private');
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setLoading(true);

    if (new Date(endDate) < new Date(startDate)) {
      setError('Trip End date cannot be before the Start date.');
      setLoading(false);
      return;
    }

    try {
      const response = await apiClient.post('/trips', {
        Title: title,
        Description: description || null,
        StartDate: startDate,
        EndDate: endDate,
        Budget: parseFloat(budget) || 0.0,
        Currency: currency,
        Visibility: visibility,
        Status: 'Draft'
      });
      const newTrip = response.data;
      navigate(`/trips/${newTrip.TripId}`);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to create trip plan.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: '640px', margin: '0 auto' }}>
      <button 
        onClick={() => navigate('/trips')} 
        style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: '0.5rem',
          background: 'none',
          border: 'none',
          color: 'var(--text-muted)',
          cursor: 'pointer',
          marginBottom: '1.5rem',
          fontWeight: 600
        }}
      >
        <ArrowLeft size={16} />
        <span>Back to Trip list</span>
      </button>

      <div className="glass-card fade-in">
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '2rem' }}>
          <Compass className="text-primary" size={28} />
          <h1 style={{ margin: '0', fontSize: '1.75rem' }}>Create Travel Itinerary</h1>
        </div>

        {error && (
          <div style={{
            backgroundColor: 'rgba(239, 68, 68, 0.1)',
            border: '1px solid var(--danger)',
            borderRadius: '8px',
            padding: '0.75rem 1rem',
            color: 'var(--danger)',
            fontSize: '0.875rem',
            marginBottom: '1.5rem'
          }}>
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label">Trip Title</label>
            <input 
              type="text" 
              className="form-input"
              required
              placeholder="e.g. Euro Summer Tour"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
            />
          </div>

          <div className="form-group">
            <label className="form-label">Trip Description</label>
            <textarea 
              className="form-input" 
              style={{ minHeight: '80px', resize: 'vertical' }}
              placeholder="Outline your general travel targets or details"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
            />
          </div>

          <div style={{ display: 'flex', gap: '1rem' }}>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">Start Date</label>
              <input 
                type="date" 
                className="form-input"
                required
                value={startDate}
                onChange={(e) => setStartDate(e.target.value)}
              />
            </div>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">End Date</label>
              <input 
                type="date" 
                className="form-input"
                required
                value={endDate}
                onChange={(e) => setEndDate(e.target.value)}
              />
            </div>
          </div>

          <div style={{ display: 'flex', gap: '1rem' }}>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">Target Budget</label>
              <input 
                type="number" 
                step="0.01"
                min="0"
                className="form-input"
                required
                value={budget}
                onChange={(e) => setBudget(e.target.value)}
              />
            </div>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">Currency</label>
              <select 
                className="form-select"
                value={currency}
                onChange={(e) => setCurrency(e.target.value)}
              >
                <option value="USD">USD ($)</option>
                <option value="EUR">EUR (€)</option>
                <option value="GBP">GBP (£)</option>
                <option value="JPY">JPY (¥)</option>
                <option value="INR">INR (₹)</option>
              </select>
            </div>
          </div>

          <div className="form-group" style={{ marginBottom: '2rem' }}>
            <label className="form-label">Sharing Visibility</label>
            <select 
              className="form-select"
              value={visibility}
              onChange={(e) => setVisibility(e.target.value)}
            >
              <option value="Private">Private (Only You)</option>
              <option value="Shared">Shared (With partners)</option>
              <option value="Public">Public (Anyone with link)</option>
            </select>
          </div>

          <button 
            type="submit" 
            className="btn btn-primary" 
            style={{ width: '100%', padding: '0.85rem' }}
            disabled={loading}
          >
            {loading ? 'Creating...' : 'Initialize Itinerary'}
          </button>
        </form>
      </div>
    </div>
  );
}
