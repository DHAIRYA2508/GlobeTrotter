# System Architecture Overview

GlobeTrotter follows a full-stack decoupled architecture designed for scale, maintainability, and rapid hackathon iteration.

```
                      [ Client Web Browser ]
                                |
                                v
               [ React + TypeScript Frontend (Vite) ]
                                | (HTTPS / REST JSON)
                                v
                [ FastAPI Application Server ]
                  /     |           |     \
          [ Auth ]  [ Trips ]  [ Expenses ] [ Community ]
                  \     |           |     /
                                v
                [ Data Access Repositories ]
                                |
                                v
                   [ MySQL: globetrotter_db ]
```

## Layered Responsibilities

### Frontend Layer (`/frontend`)
- UI Presentation: Pure React TypeScript components (`src/components/ui`).
- Feature Modules: Encapsulated business features (`src/features/<domain>`).
- API Client: Centralized Axios/Fetch API wrapper (`src/api/client.ts`).

### Backend Layer (`/backend`)
- **API Controllers (`app/api/v1`)**: Handles incoming HTTP requests, validates request payloads with Pydantic DTOs, and returns HTTP JSON responses.
- **Domain Services (`app/services`)**: Implements core business logic, validations, and workflow orchestration.
- **Data Repositories (`app/repositories`)**: Encapsulates raw database queries and SQLAlchemy ORM operations.
- **Models (`app/models`)**: Defines SQL entity models mapped to `globetrotter_db`.
