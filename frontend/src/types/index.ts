export interface User {
  id: string;
  username: string;
  email: string;
  firstName?: string;
  lastName?: string;
  role: 'User' | 'Admin';
}

export interface Trip {
  id: string;
  title: string;
  description?: string;
  startDate: string;
  endDate: string;
  budget: number;
  currency: string;
  status: 'Draft' | 'Confirmed' | 'Cancelled' | 'Archived';
  coverImage?: string;
  visibility?: 'Private' | 'Shared' | 'Public';
  stops?: any[];
  shareToken?: string;
}

export interface City {
  id: string;
  name: string;
  country: string;
  description?: string;
  heroImage?: string;
}

export interface Activity {
  id: string;
  title: string;
  cityId: string;
  category: string;
  estimatedCost: number;
  durationMinutes: number;
}

export interface Expense {
  id: string;
  tripId: string;
  categoryId: string;
  title: string;
  amount: number;
  currency: string;
  expenseDate: string;
}
