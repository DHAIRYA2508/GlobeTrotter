# 🌍 GlobeTrotter — Smart Multi-City Travel Planner

GlobeTrotter is a personalized, full-stack multi-city travel planning platform designed to streamline itinerary generation, budget calculation, accommodation & transport logging, interactive timeline scheduling, and community travel sharing.

**GitHub Repository**: [https://github.com/DHAIRYA2508/GlobeTrotter](https://github.com/DHAIRYA2508/GlobeTrotter)

---

## ✨ Key Features & Capabilities

- 🏙️ **Multi-City Trip Builder**: Map out multi-stop itineraries with custom arrival/departure dates, stopover order, and city notes.
- 🏨 **Accommodation & Transport Logger**: Track hotels, check-in/out dates, cost breakdowns, flight/train/bus details, and booking references per stopover.
- 📅 **Auto-Generated Day Scheduler**: Automatically generates daily itinerary slots for each date of a stopover, enabling activity scheduling and time tracking.
- 🗺️ **Vertical Trip Timeline**: Interactive visual calendar and chronological timeline view showing day-by-day travel progression and expenses.
- 💰 **Budget Tracker & Expense Management**: Record real-time expenses by category (Sightseeing, Food & Dining, Transport, Lodging) with currency conversion and budget warning analytics.
- 🔍 **Interactive Destinations & Activities Catalog**: Instant search-as-you-type and modal preview popups for top global cities and curated activities.
- 🌐 **Community Feed & Public Trip Sharing**: Share public travel itineraries via unique share tokens and interact with posts in the global traveler community.
- 📊 **Admin Analytics Dashboard**: Live MySQL reporting views monitoring total users, trip trends, popular destinations, and system metrics.

---

## 🏗️ Architecture Overview

GlobeTrotter adopts a **Layered Modular Architecture** with clean decoupling across layers:

- **Frontend (`/frontend`)**: Built with React 18, TypeScript, and Vite on port `5174`. Features a dark-mode glassmorphism design system, responsive layouts, AuthContext JWT persistence, and Axios client abstractions.
- **Backend (`/backend`)**: Python FastAPI backend structured with REST Controllers, Domain Services, Repositories, Pydantic v2 Schemas, and SQLAlchemy ORM Models.
- **Database (`/database`)**: Normalized MySQL 8.0+ relational database (`globetrotter_db`) with InnoDB storage, 21 tables, database views, and automated seed scripts.

---

## 📁 Workspace Directory Structure

```text
GlobeTrotter/
├── frontend/             # React + TypeScript Web Application (Port 5174)
│   ├── src/
│   │   ├── api/          # Global API client setup & Axios interceptors
│   │   ├── components/   # Atomic UI & layout components
│   │   ├── context/      # AuthContext & ToastContext providers
│   │   ├── layouts/      # AppLayout, AuthLayout, AdminLayout wrappers
│   │   ├── pages/        # Product view screens (12 views)
│   │   ├── styles/       # HSL dark-mode CSS tokens & glassmorphism system
│   │   └── types/        # TypeScript interfaces & DTO definitions
├── backend/              # FastAPI Backend API Service (Port 8000)
│   ├── app/
│   │   ├── api/v1/       # REST API endpoints & route handlers
│   │   ├── core/         # Dynamic config & Database session setup
│   │   ├── models/       # SQLAlchemy ORM models (globetrotter_db)
│   │   ├── repositories/ # Data Access Layer
│   │   ├── schemas/      # Pydantic request/response validation
│   │   └── services/     # Core domain business logic
├── database/             # Database Management (globetrotter_db)
│   ├── migrations/       # SQL migration scripts
│   ├── schema/           # Baseline DDL schema reference (21 tables)
│   ├── seeds/            # Initial reference data seeds
│   └── scripts/          # Automated database setup & test suite
└── docs/                 # System documentation & specifications
```

---

## 🚀 Quick Setup Instructions

### 1. Database Setup (MySQL 8.0+)
Create `backend/.env` (see `backend/.env.example`) with your local MySQL credentials:
```ini
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=globetrotter_db
DB_USER=root
DB_PASSWORD=your_mysql_password
SECRET_KEY=super-secret-jwt-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

Run the automated database initialization & test script:
```bash
cd backend
uv run python ../database/scripts/setup_and_test_db.py
```
*(This creates `globetrotter_db`, creates all 21 tables, seeds master data, applies analytics views, and verifies 17 tests pass).*

### 2. Backend Setup (FastAPI)
```bash
cd backend
uv run python run.py
```
- **API Base URL**: `http://127.0.0.1:8000/api/v1`
- **Swagger API Docs**: `http://127.0.0.1:8000/docs`

### 3. Frontend Setup (React + Vite)
```bash
cd frontend
npm install
npm run dev
```
- **Web App URL**: `http://localhost:5174`

---

## 🔀 Version Control & Git Branching Strategy

- **`development`**: Active collaboration branch for team features and pull requests.
- **`main`**: Production-ready releases and stable builds.
