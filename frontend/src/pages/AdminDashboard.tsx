import React, { useEffect, useState } from 'react';
import { apiClient } from '../api/client';
import { ShieldAlert, TrendingUp, BarChart2, Users, MapPin } from 'lucide-react';

export default function AdminDashboard() {
  const [popularCities, setPopularCities] = useState<any[]>([]);
  const [popularActivities, setPopularActivities] = useState<any[]>([]);
  const [trends, setTrends] = useState<any[]>([]);
  const [engagement, setEngagement] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchAnalytics = async () => {
      try {
        const [citiesRes, activitiesRes, trendsRes, engagementRes] = await Promise.all([
          apiClient.get('/admin/popular/cities'),
          apiClient.get('/admin/popular/activities'),
          apiClient.get('/admin/trends/trips'),
          apiClient.get('/admin/trends/user-engagement')
        ]);
        setPopularCities(citiesRes.data || []);
        setPopularActivities(activitiesRes.data || []);
        setTrends(trendsRes.data || []);
        setEngagement(engagementRes.data || []);
      } catch (err) {
        console.error('Error fetching admin analytics:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchAnalytics();
  }, []);

  if (loading) {
    return (
      <div style={{ display: 'flex', minHeight: '80vh', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading analytics views...</p>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2.5rem' }}>
      <div className="glass-card" style={{ display: 'flex', alignItems: 'center', gap: '1rem', borderLeft: '4px solid var(--accent)' }}>
        <ShieldAlert size={32} style={{ color: 'var(--accent)' }} />
        <div>
          <h1 style={{ margin: '0', fontSize: '1.75rem' }} className="gradient-text">Admin Analytics Center</h1>
          <p style={{ color: 'var(--text-muted)', margin: '0' }}>Platform engagement metrics and traveler trends</p>
        </div>
      </div>

      <div className="responsive-grid-2col" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '2rem', flexWrap: 'wrap' }}>
        {/* Popular Cities */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.15rem', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <MapPin size={18} className="text-primary" />
            <span>Popular Destinations</span>
          </h2>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '0.85rem' }}>
            <thead>
              <tr style={{ borderBottom: '1px solid var(--border-color)', color: 'var(--text-muted)' }}>
                <th style={{ padding: '0.5rem 0' }}>City</th>
                <th>Country</th>
                <th>Total Stops</th>
                <th>Bookmarks</th>
              </tr>
            </thead>
            <tbody>
              {popularCities.map((c, i) => (
                <tr key={i} style={{ borderBottom: '1px solid rgba(255,255,255,0.02)' }}>
                  <td style={{ padding: '0.75rem 0', fontWeight: 'bold' }}>{c.CityName}</td>
                  <td>{c.CountryName}</td>
                  <td>{c.TotalTripStops}</td>
                  <td>{c.UserBookmarkCount}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Popular Activities */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.15rem', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <TrendingUp size={18} style={{ color: 'var(--success)' }} />
            <span>Top Activities Added</span>
          </h2>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '0.85rem' }}>
            <thead>
              <tr style={{ borderBottom: '1px solid var(--border-color)', color: 'var(--text-muted)' }}>
                <th style={{ padding: '0.5rem 0' }}>Activity</th>
                <th>City</th>
                <th>Times Added</th>
                <th>Cost</th>
              </tr>
            </thead>
            <tbody>
              {popularActivities.map((a, i) => (
                <tr key={i} style={{ borderBottom: '1px solid rgba(255,255,255,0.02)' }}>
                  <td style={{ padding: '0.75rem 0', fontWeight: 'bold' }}>{a.ActivityTitle}</td>
                  <td>{a.CityName}</td>
                  <td>{a.TimesAddedToItineraries}</td>
                  <td>{a.Currency} {Number(a.EstimatedCost).toFixed(2)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Monthly Trip Trends */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.15rem', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <BarChart2 size={18} className="text-primary" />
            <span>Monthly Trip Trends</span>
          </h2>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '0.85rem' }}>
            <thead>
              <tr style={{ borderBottom: '1px solid var(--border-color)', color: 'var(--text-muted)' }}>
                <th style={{ padding: '0.5rem 0' }}>Month</th>
                <th>Status</th>
                <th>Trips Created</th>
                <th>Total Budgets</th>
              </tr>
            </thead>
            <tbody>
              {trends.map((t, i) => (
                <tr key={i} style={{ borderBottom: '1px solid rgba(255,255,255,0.02)' }}>
                  <td style={{ padding: '0.75rem 0', fontWeight: 'bold' }}>{t.CreationMonth}</td>
                  <td>{t.TripStatus}</td>
                  <td>{t.TotalTripsCreated}</td>
                  <td>{t.TotalBudgetSum ? `$${Number(t.TotalBudgetSum).toLocaleString()}` : '$0.00'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* User Engagement */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.15rem', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Users size={18} style={{ color: 'var(--accent)' }} />
            <span>User Engagement Logs</span>
          </h2>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '0.85rem' }}>
            <thead>
              <tr style={{ borderBottom: '1px solid var(--border-color)', color: 'var(--text-muted)' }}>
                <th style={{ padding: '0.5rem 0' }}>User</th>
                <th>Trips</th>
                <th>Posts</th>
                <th>Likes</th>
                <th>Comments</th>
              </tr>
            </thead>
            <tbody>
              {engagement.map((u, i) => (
                <tr key={i} style={{ borderBottom: '1px solid rgba(255,255,255,0.02)' }}>
                  <td style={{ padding: '0.75rem 0', fontWeight: 'bold' }}>{u.Username}</td>
                  <td>{u.TotalTripsCreated}</td>
                  <td>{u.TotalCommunityPosts}</td>
                  <td>{u.TotalPostsLiked}</td>
                  <td>{u.TotalCommentsMade}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
