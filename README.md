# 🌍 GlobeTrotter

GlobeTrotter is a personalized multi-city travel planning platform designed to streamline travel itinerary generation, budget calculation, multi-destination management, and social travel sharing.

**GitHub Repository**: [https://github.com/DHAIRYA2508/GlobeTrotter](https://github.com/DHAIRYA2508/GlobeTrotter)

---

## 🏗️ Architecture Overview

GlobeTrotter adopts a **Layered Modular Architecture** with clear decoupling across layers:

- **Frontend (`/frontend`)**: React + TypeScript + Vite, using domain-driven feature modules (`src/features/`), centralized atomic UI components (`src/components/ui/`), and a clean API abstraction layer.
- **Backend (`/backend`)**: Python FastAPI application structured cleanly around Controllers, Domain Services, Data Access Repositories, Pydantic Schemas, and SQLAlchemy ORM Models.
- **Database (`/database`)**: Dedicated workspace for `globetrotter_db` (MySQL 8.0+ / InnoDB / utf8mb4) storing versioned migrations, seeds, views, DDL schema, and management scripts.
- **Documentation (`/docs`)**: Architecture specifications, API endpoints documentation, database ERDs, and development guides.

---

## 📁 Workspace Directory Structure

```text
GlobeTrotter/
├── frontend/             # React + TypeScript Web Application
│   ├── src/
│   │   ├── api/          # Global API client setup
│   │   ├── components/   # Atomic UI & layout components
│   │   ├── features/     # Feature-oriented domain modules (auth, trips, itinerary, etc.)
│   │   ├── pages/        # Router view screens
│   │   └── types/        # TypeScript interfaces & DTO definitions
├── backend/              # FastAPI Backend API Service
│   ├── app/
│   │   ├── api/v1/       # REST API endpoints / route handlers
│   │   ├── services/     # Core domain business logic
│   │   ├── repositories/ # Database query / Data access layer
│   │   ├── models/       # Database ORM models (globetrotter_db)
│   │   └── schemas/      # Pydantic request/response validation
├── database/             # Database Management (globetrotter_db)
│   ├── migrations/       # SQL migration scripts
│   ├── seeds/            # Initial reference data seeds
│   ├── schema/           # Baseline DDL schema reference
│   └── views/            # Analytics and reporting SQL views
├── docs/                 # System documentation & specs
├── scripts/              # Root automation scripts
└── tests/                # E2E & integration test suites
```

---

## 👥 Parallel Development Guide (Team of 3)

1. **Developer A (Frontend Lead)**: Focuses on `frontend/src/features/`, `frontend/src/pages/`, and `frontend/src/components/`.
2. **Developer B (Backend API Lead)**: Focuses on `backend/app/api/`, `backend/app/services/`, and `backend/app/auth/`.
3. **Developer C (Data & Integration Lead)**: Focuses on `database/`, `backend/app/repositories/`, `backend/app/models/`, and `backend/app/api/v1/admin.py`.

---

## 🚀 Quick Setup Instructions

### 0. Database Setup (MySQL 8.0+)
Create `backend/.env` (see `backend/.env.example`) with your local MySQL credentials, then run:
```bash
cd database/scripts
pip install pymysql python-dotenv
python setup_and_test_db.py
```
This creates `globetrotter_db`, applies `database/schema/globetrotter_db_schema.sql`, loads
`database/seeds/01_master_seed.sql`, applies the analytics views, and runs 17 integration
checks end-to-end. It seeds a working admin account: `admin_dhairya` / `Password123#`
(email `admin@globetrotter.com`), plus demo travelers and destinations.

### Backend Setup (FastAPI)
```bash
cd backend
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env   # then fill in DB_* and SECRET_KEY
python run.py
```
API docs: http://127.0.0.1:8000/docs

### Frontend Setup (React + Vite)
```bash
cd frontend
npm install
cp .env.example .env   # defaults to http://127.0.0.1:8000/api/v1
npm run dev
```
App: http://localhost:5173 — log in with the seeded admin account above, or register a new user.
