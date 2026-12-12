# Fantasy Football Data Platform

A Python-based fantasy football data platform for data ingestion,
relational database management, REST API development and analytics.

The project demonstrates an end-to-end data workflow, from raw CSV
files to structured data storage, analytical queries and API-based
data access.

## Key Features

- CSV data ingestion into a relational SQLite database.
- SQLAlchemy ORM models and database relationships.
- Data retrieval and analytical queries.
- REST API built with FastAPI.
- Pydantic response schemas.
- Player filtering, pagination and query parameter validation.
- Interactive API documentation with Swagger UI.
- Automated database and API testing with pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SQLite | Relational database |
| SQLAlchemy | Object-relational mapping and database queries |
| FastAPI | REST API development |
| Pydantic | Response validation and serialization |
| Uvicorn | ASGI server |
| pytest | Automated testing |
| Git & GitHub | Version control |

## Project Architecture

```text
CSV Data
    |
Data Ingestion
    |
SQLite Database
    |
SQLAlchemy ORM
    |
CRUD & Analytical Queries
    |
FastAPI & Pydantic
    |
API Consumers
```

## Project Structure

```text
fantasy-football-data-platform/
├── data/
│   ├── player_data.csv
│   ├── performance_data.csv
│   ├── league_data.csv
│   ├── team_data.csv
│   └── team_player_data.csv
├── sql/
│   └── schema.sql
├── src/
│   └── fantasy_football/
│       ├── __init__.py
│       ├── config.py
│       ├── database.py
│       ├── data_ingestion.py
│       ├── models.py
│       ├── crud.py
│       ├── schemas.py
│       └── main.py
├── tests/
│   ├── conftest.py
│   ├── test_crud.py
│   └── test_api.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Dataset

The relational database contains five tables:

| Table | Records |
|---|---:|
| player | 1,018 |
| performance | 17,306 |
| league | 5 |
| team | 20 |
| team_player | 140 |
| **Total** | **18,489** |

### Database Relationships

- League to Team: one-to-many.
- Player to Performance: one-to-many.
- Team to Player: many-to-many through the team_player table.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/RafalNowocien/fantasy-football-data-platform.git
cd fantasy-football-data-platform
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Initialize the database and import the dataset:

```bash
python -c "from src.fantasy_football.database import initialize_database; initialize_database()"
python -c "from src.fantasy_football.data_ingestion import ingest_data; ingest_data()"
```

Run the initialization and ingestion commands only once
for a new database.

Start the API server:

```bash
uvicorn src.fantasy_football.main:app --reload
```

Interactive API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Selected API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | API health check |
| GET | `/players` | Retrieve players |
| GET | `/players/{player_id}` | Retrieve a specific player |
| GET | `/players/{player_id}/performance` | Player performance records |
| GET | `/players/{player_id}/total-points` | Total fantasy points |
| GET | `/players/{player_id}/average-points` | Average fantasy points |
| GET | `/players/{player_id}/teams` | Player team memberships |
| GET | `/analytics/counts` | Database entity counts |
| GET | `/analytics/players-by-position` | Player distribution by position |
| GET | `/analytics/average-points-by-position` | Average points by position |
| GET | `/analytics/top-players` | Player rankings |

### Example API Requests

Retrieve quarterbacks:

```http
GET /players?position=QB
```

Retrieve a paginated list of players:

```http
GET /players?limit=20&offset=0
```

Retrieve the ten highest-scoring players:

```http
GET /analytics/top-players?limit=10
```

## Automated Testing

The project includes 16 automated tests:

- 8 database and analytical query tests.
- 8 REST API tests.

Tests use an isolated in-memory SQLite database and shared
pytest fixtures, without modifying the main database.

Run the test suite:

```bash
python -m pytest -v
```

## Development Roadmap

- [x] Project structure and configuration
- [x] SQLite database and CSV data ingestion
- [x] SQLAlchemy ORM layer
- [x] CRUD operations and analytical queries
- [x] REST API development
- [x] Automated testing
- [ ] Exploratory data analysis
- [ ] Interactive analytical dashboard
- [ ] Continuous integration

## Project Status

Under active development.

## Acknowledgements

This project was loosely inspired by Ryan Day's book
*Interfejsy API w AI i Data Science. Programowanie
w Pythonie z użyciem FastAPI*.

While the book served as an initial learning resource,
the project structure and architecture were redesigned
from scratch. Implementation choices, functionality and
further development follow an independent direction.

Selected source materials are used with the author's permission.
