import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { apiClient } from '../api/client';
import { Trip, Expense } from '../types';
import { DollarSign, Plus, Trash2, Tag, Calendar, PieChart, Info } from 'lucide-react';

interface CategoryResponse {
  ExpenseCategoryId: string;
  CategoryName: string;
}

interface BudgetSummary {
  OverallBudget: number;
  TotalSpent: number;
  RemainingBudget: number;
  CategoryBreakdown: any[];
}

export default function BudgetTracker() {
  const { tripId } = useParams<{ tripId: string }>();
  const [trip, setTrip] = useState<Trip | null>(null);
  const [expenses, setExpenses] = useState<any[]>([]);
  const [categories, setCategories] = useState<CategoryResponse[]>([]);
  const [summary, setSummary] = useState<BudgetSummary | null>(null);
  const [loading, setLoading] = useState(true);

  // Form states
  const [title, setTitle] = useState('');
  const [amount, setAmount] = useState('');
  const [expenseDate, setExpenseDate] = useState('');
  const [selectedCategoryId, setSelectedCategoryId] = useState('');
  const [notes, setNotes] = useState('');
  const [formError, setFormError] = useState<string | null>(null);

  const fetchData = async () => {
    try {
      const [tripRes, expensesRes, categoriesRes, budgetRes] = await Promise.all([
        apiClient.get(`/trips/${tripId}`),
        apiClient.get(`/expenses/trips/${tripId}`),
        apiClient.get('/expenses/categories'),
        apiClient.get(`/expenses/trips/${tripId}/budget`)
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

      setExpenses(expensesRes.data || []);
      setCategories(categoriesRes.data || []);
      
      const b = budgetRes.data;
      setSummary({
        OverallBudget: Number(b.OverallBudget),
        TotalSpent: Number(b.TotalSpent),
        RemainingBudget: Number(b.RemainingBudget),
        CategoryBreakdown: b.CategoryBreakdown || []
      });
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, [tripId]);

  const handleAddExpense = async (e: React.FormEvent) => {
    e.preventDefault();
    setFormError(null);

    if (!title || !amount || !expenseDate || !selectedCategoryId) {
      setFormError('Please fill in all required fields.');
      return;
    }

    try {
      await apiClient.post(`/expenses/trips/${tripId}`, {
        ExpenseCategoryId: selectedCategoryId,
        PaidByUserId: trip?.id || 'usr-traveler-002', // fallback or currently logged in user id
        Title: title,
        Amount: parseFloat(amount),
        Currency: trip?.currency || 'USD',
        ExpenseDate: expenseDate,
        Notes: notes || null
      });

      setTitle('');
      setAmount('');
      setExpenseDate('');
      setSelectedCategoryId('');
      setNotes('');
      fetchData();
    } catch (err: any) {
      setFormError(err.response?.data?.detail || 'Failed to record expense.');
    }
  };

  const handleDeleteExpense = async (expenseId: string) => {
    if (!window.confirm('Delete this logged expense?')) return;
    try {
      await apiClient.delete(`/expenses/${expenseId}/trips/${tripId}`);
      fetchData();
    } catch (err) {
      console.error(err);
    }
  };

  if (loading || !trip || !summary) {
    return (
      <div style={{ display: 'flex', minHeight: '80vh', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading budget statistics...</p>
      </div>
    );
  }

  const spendPercentage = trip.budget > 0 ? (summary.TotalSpent / trip.budget) * 100 : 0;
  const isOverBudget = summary.RemainingBudget < 0;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      {/* Header Banner */}
      <div className="glass-card">
        <h1 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>{trip.title}</h1>
        <p style={{ color: 'var(--text-muted)' }}>Track estimated and actual expenses</p>
      </div>

      {/* Sub Navigation */}
      <div style={{ display: 'flex', borderBottom: '1px solid var(--border-color)', gap: '1.5rem', paddingBottom: '0.5rem' }}>
        <Link to={`/trips/${tripId}`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Stop Stops
        </Link>
        <Link to={`/trips/${tripId}/itinerary`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Day Scheduler
        </Link>
        <Link to={`/trips/${tripId}/budget`} style={{ fontWeight: 'bold', color: 'var(--primary)', borderBottom: '2px solid var(--primary)', paddingBottom: '0.5rem' }}>
          Budget Breakdown
        </Link>
        <Link to={`/trips/${tripId}/calendar`} style={{ color: 'var(--text-muted)', paddingBottom: '0.5rem' }}>
          Calendar / Timeline
        </Link>
      </div>

      {/* Budget Summary Widgets */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '1.5rem' }}>
        <div className="glass-card">
          <div style={{ color: 'var(--text-muted)', fontSize: '0.85rem', textTransform: 'uppercase', marginBottom: '0.5rem' }}>Total Budget</div>
          <div style={{ fontSize: '1.75rem', fontWeight: 'bold' }}>{trip.currency} {summary.OverallBudget.toFixed(2)}</div>
        </div>

        <div className="glass-card">
          <div style={{ color: 'var(--text-muted)', fontSize: '0.85rem', textTransform: 'uppercase', marginBottom: '0.5rem' }}>Total Spent</div>
          <div style={{ fontSize: '1.75rem', fontWeight: 'bold', color: isOverBudget ? 'var(--danger)' : 'var(--text-main)' }}>
            {trip.currency} {summary.TotalSpent.toFixed(2)}
          </div>
        </div>

        <div className="glass-card">
          <div style={{ color: 'var(--text-muted)', fontSize: '0.85rem', textTransform: 'uppercase', marginBottom: '0.5rem' }}>Remaining</div>
          <div style={{ fontSize: '1.75rem', fontWeight: 'bold', color: isOverBudget ? 'var(--danger)' : 'var(--success)' }}>
            {trip.currency} {summary.RemainingBudget.toFixed(2)}
          </div>
        </div>
      </div>

      {/* Progress Indicator */}
      <div className="glass-card">
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem', fontSize: '0.9rem' }}>
          <span>Budget Spent Progress</span>
          <span style={{ fontWeight: 'bold' }}>{spendPercentage.toFixed(1)}%</span>
        </div>
        <div className="progress-bar-container">
          <div 
            className={`progress-bar-fill ${spendPercentage > 100 ? 'danger' : spendPercentage > 85 ? 'warning' : ''}`}
            style={{ width: `${Math.min(spendPercentage, 100)}%` }}
          />
        </div>
      </div>

      <div className="responsive-grid-2col" style={{ display: 'grid', gridTemplateColumns: '1.5fr 1fr', gap: '2rem', alignItems: 'start' }}>
        
        {/* Expenses List */}
        <div>
          <h2>Expense Ledger</h2>
          {expenses.length === 0 ? (
            <div className="glass-card" style={{ textAlign: 'center', padding: '4rem 2rem', borderStyle: 'dashed' }}>
              <DollarSign size={36} style={{ color: 'var(--text-muted)', marginBottom: '0.75rem' }} />
              <h3>No expenses logged yet</h3>
              <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>
                Start tracking transportation, hotel bookings, and dining costs.
              </p>
            </div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
              {expenses.map((exp) => (
                <div key={exp.ExpenseId} className="glass-card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      <span style={{ fontWeight: 600 }}>{exp.Title}</span>
                      <span style={{ fontSize: '0.7rem', backgroundColor: 'rgba(255,255,255,0.05)', border: '1px solid var(--border-color)', padding: '0.2rem 0.5rem', borderRadius: '4px', textTransform: 'capitalize' }}>
                        {exp.category?.CategoryName}
                      </span>
                    </div>
                    <div style={{ display: 'flex', gap: '1rem', marginTop: '0.25rem', fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '0.25rem' }}>
                        <Calendar size={12} />
                        <span>{new Date(exp.ExpenseDate).toLocaleDateString()}</span>
                      </div>
                      {exp.Notes && <div>{exp.Notes}</div>}
                    </div>
                  </div>

                  <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                    <span style={{ fontWeight: 'bold' }}>{exp.Currency} {Number(exp.Amount).toFixed(2)}</span>
                    <button 
                      onClick={() => handleDeleteExpense(exp.ExpenseId)}
                      style={{ background: 'none', border: 'none', color: 'var(--danger)', cursor: 'pointer' }}
                    >
                      <Trash2 size={16} />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Log Expense Form */}
        <div className="glass-card">
          <h2 style={{ fontSize: '1.25rem', marginBottom: '1.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Plus size={20} className="text-primary" />
            <span>Log New Expense</span>
          </h2>

          {formError && (
            <div style={{ backgroundColor: 'rgba(239,68,68,0.1)', border: '1px solid var(--danger)', padding: '0.75rem', borderRadius: '8px', color: 'var(--danger)', fontSize: '0.8rem', marginBottom: '1rem' }}>
              {formError}
            </div>
          )}

          <form onSubmit={handleAddExpense}>
            <div className="form-group">
              <label className="form-label">Expense Title</label>
              <input type="text" className="form-input" required value={title} onChange={e => setTitle(e.target.value)} placeholder="e.g. Flight to Rome" />
            </div>

            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <div className="form-group" style={{ flex: 1 }}>
                <label className="form-label">Amount</label>
                <input type="number" step="0.01" min="0.01" className="form-input" required value={amount} onChange={e => setAmount(e.target.value)} placeholder="0.00" />
              </div>
              <div className="form-group" style={{ flex: 1 }}>
                <label className="form-label">Date</label>
                <input type="date" className="form-input" required value={expenseDate} onChange={e => setExpenseDate(e.target.value)} />
              </div>
            </div>

            <div className="form-group">
              <label className="form-label">Category</label>
              <select className="form-select" required value={selectedCategoryId} onChange={e => setSelectedCategoryId(e.target.value)}>
                <option value="">-- select category --</option>
                {categories.map(c => (
                  <option key={c.ExpenseCategoryId} value={c.ExpenseCategoryId}>{c.CategoryName}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label className="form-label">Notes</label>
              <textarea className="form-input" style={{ minHeight: '50px' }} value={notes} onChange={e => setNotes(e.target.value)} placeholder="Optional logs details" />
            </div>

            <button type="submit" className="btn btn-primary" style={{ width: '100%', marginTop: '1rem' }}>
              Record Expense
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}
