import React, { useEffect, useState } from 'react';
import { apiClient } from '../api/client';
import { useAuth } from '../context/AuthContext';
import { User, Shield, Info } from 'lucide-react';

export default function UserProfile() {
  const { user, refreshUser } = useAuth();
  const [firstName, setFirstName] = useState('');
  const [lastName, setLastName] = useState('');
  const [phoneNumber, setPhoneNumber] = useState('');
  const [city, setCity] = useState('');
  const [country, setCountry] = useState('');
  const [bio, setBio] = useState('');

  // Preference details
  const [travelStyle, setTravelStyle] = useState('');
  const [emergencyName, setEmergencyName] = useState('');
  const [emergencyPhone, setEmergencyPhone] = useState('');

  const [message, setMessage] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (user) {
      setFirstName(user.firstName || '');
      setLastName(user.lastName || '');
      // Fetch details from API
      const loadProfile = async () => {
        try {
          const [uRes, pRes] = await Promise.all([
            apiClient.get('/users/me'),
            apiClient.get('/users/me/profile')
          ]);
          const u = uRes.data;
          setFirstName(u.FirstName || '');
          setLastName(u.LastName || '');
          setPhoneNumber(u.PhoneNumber || '');
          setCity(u.City || '');
          setCountry(u.Country || '');
          setBio(u.Bio || '');

          const p = pRes.data;
          setTravelStyle(p.TravelStyle || '');
          setEmergencyName(p.EmergencyContactName || '');
          setEmergencyPhone(p.EmergencyContactPhone || '');
        } catch (e) {
          console.error(e);
        }
      };
      loadProfile();
    }
  }, [user]);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setMessage(null);

    try {
      await Promise.all([
        apiClient.put('/users/me', {
          FirstName: firstName || null,
          LastName: lastName || null,
          PhoneNumber: phoneNumber || null,
          City: city || null,
          Country: country || null,
          Bio: bio || null
        }),
        apiClient.put('/users/me/profile', {
          TravelStyle: travelStyle || null,
          EmergencyContactName: emergencyName || null,
          EmergencyContactPhone: emergencyPhone || null,
          PreferencesJSON: '{}'
        })
      ]);
      await refreshUser();
      setMessage('Profile settings saved successfully!');
    } catch (err) {
      console.error(err);
      setMessage('Failed to save profile changes.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: '720px', margin: '0 auto' }}>
      <h1 className="gradient-text" style={{ fontSize: '2rem', marginBottom: '0.25rem' }}>My Profile</h1>
      <p style={{ color: 'var(--text-muted)', marginBottom: '2rem' }}>Configure user account details and emergency travel contact details</p>

      {message && (
        <div style={{
          backgroundColor: message.includes('failed') ? 'rgba(239, 68, 68, 0.1)' : 'rgba(16, 185, 129, 0.1)',
          border: message.includes('failed') ? '1px solid var(--danger)' : '1px solid var(--success)',
          color: message.includes('failed') ? 'var(--danger)' : 'var(--success)',
          padding: '0.75rem 1rem',
          borderRadius: '8px',
          fontSize: '0.875rem',
          marginBottom: '1.5rem',
          display: 'flex',
          alignItems: 'center',
          gap: '0.5rem'
        }}>
          <Info size={16} />
          <span>{message}</span>
        </div>
      )}

      <form onSubmit={handleSave} style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
        {/* Core Profile */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.25rem', marginBottom: '1.25rem', borderBottom: '1px solid var(--border-color)', paddingBottom: '0.5rem' }}>
            Account Settings
          </h2>
          
          <div style={{ display: 'flex', gap: '1rem' }}>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">First Name</label>
              <input type="text" className="form-input" value={firstName} onChange={e => setFirstName(e.target.value)} />
            </div>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">Last Name</label>
              <input type="text" className="form-input" value={lastName} onChange={e => setLastName(e.target.value)} />
            </div>
          </div>

          <div style={{ display: 'flex', gap: '1rem' }}>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">Phone Number</label>
              <input type="text" className="form-input" value={phoneNumber} onChange={e => setPhoneNumber(e.target.value)} placeholder="+1 555-0199" />
            </div>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">Resident City</label>
              <input type="text" className="form-input" value={city} onChange={e => setCity(e.target.value)} />
            </div>
          </div>

          <div className="form-group">
            <label className="form-label">Resident Country</label>
            <input type="text" className="form-input" value={country} onChange={e => setCountry(e.target.value)} />
          </div>

          <div className="form-group">
            <label className="form-label">Bio (Traveler Profile)</label>
            <textarea className="form-input" style={{ minHeight: '80px', resize: 'vertical' }} value={bio} onChange={e => setBio(e.target.value)} placeholder="Tell us about yourself..." />
          </div>
        </div>

        {/* Preference Profile */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.25rem', marginBottom: '1.25rem', borderBottom: '1px solid var(--border-color)', paddingBottom: '0.5rem' }}>
            Travel style & emergency contacts
          </h2>

          <div className="form-group">
            <label className="form-label">Preferred Travel Style</label>
            <select className="form-select" value={travelStyle} onChange={e => setTravelStyle(e.target.value)}>
              <option value="">-- select style --</option>
              <option value="Adventure">Adventure & Hiking 🥾</option>
              <option value="Leisure">Relaxation & Spa 🧖</option>
              <option value="Culinary">Food & Culinary Walking tours 🍷</option>
              <option value="Cultural">Arts, Museums & Theater 🖼️</option>
              <option value="Budget">Budget Backpacking 🎒</option>
            </select>
          </div>

          <div style={{ display: 'flex', gap: '1rem' }}>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">Emergency Contact Name</label>
              <input type="text" className="form-input" value={emergencyName} onChange={e => setEmergencyName(e.target.value)} placeholder="Contact Name" />
            </div>
            <div className="form-group" style={{ flex: 1 }}>
              <label className="form-label">Emergency Contact Phone</label>
              <input type="text" className="form-input" value={emergencyPhone} onChange={e => setEmergencyPhone(e.target.value)} placeholder="Contact Phone" />
            </div>
          </div>
        </div>

        <button type="submit" className="btn btn-primary" style={{ padding: '0.85rem', width: '100%', justifyContent: 'center' }} disabled={loading}>
          {loading ? 'Saving Changes...' : 'Save Profile Settings'}
        </button>
      </form>
    </div>
  );
}
