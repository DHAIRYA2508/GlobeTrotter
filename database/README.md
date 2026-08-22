# 🗄️ GlobeTrotter Database (`globetrotter_db`)

This directory houses all SQL DDL schemas, versioned migrations, seed datasets, database views, and database maintenance scripts for `globetrotter_db`.

---

## 📌 Naming Conventions & Standards

- **Target Database**: `globetrotter_db`
- **Engine**: MySQL 8.0+ / MariaDB compatible (InnoDB)
- **Character Set**: `utf8mb4` with collation `utf8mb4_unicode_ci`
- **Primary Keys**: UUID strings stored as `VARCHAR(38)` or `CHAR(36)` consistent with reference architecture.
- **Audit Columns**:
  - `CreatedBy` (VARCHAR(38), NULLable for public actions)
  - `CreatedOn` (DATETIME DEFAULT CURRENT_TIMESTAMP)
  - `UpdatedBy` (VARCHAR(38), NULLable)
  - `UpdatedOn` (DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP)
- **Table Naming**: Lowercase snake_case pluralized (e.g. `users`, `trips`, `trip_stops`, `itinerary_days`, `itinerary_items`, `expenses`, `community_posts`).
- **Foreign Keys**: Explicit naming pattern `fk_{source_table}_{target_table}_{column}` with appropriate `ON DELETE CASCADE` or `RESTRICT`.

---

## 📂 Directory Layout

- `schema/`: Full baseline database initialization DDL scripts.
- `migrations/`: Sequential migration files (e.g., `001_initial_schema.sql`).
- `seeds/`: Initial master dataset insertion scripts (Countries, Cities, Categories).
- `views/`: SQL View scripts for analytics and aggregations.
- `scripts/`: Shell/Python utility scripts for database resetting, seeding, and backups.
