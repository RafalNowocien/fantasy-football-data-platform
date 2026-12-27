
# Fantasy Football Data Platform

An end-to-end fantasy football data platform designed to integrate
data engineering, API development, data analytics, visualization
and machine learning within a single modular system.

The platform is being developed as three interconnected but
individually documented and presentable subprojects, sharing
a common dataset and technological foundation.

## Platform Overview

| Project | Focus | Status |
|---|---|---|
| I — Data & API Engineering | Relational databases, data ingestion, REST API, testing, CI, Docker and Python SDK | In progress |
| II — Data Analytics & Visualization | Exploratory data analysis, analytical pipelines and interactive dashboards | Planned |
| III — Machine Learning & AI | Predictive modelling, model evaluation and API integration | Planned |

### Project I — Data & API Engineering

Development of the platform's core data infrastructure and
programmatic data access layer.

The project covers relational database design, CSV data ingestion,
object-relational mapping, REST API development, automated testing,
continuous integration, containerization and a planned Python
API Client / SDK.

**Core technologies:** Python, SQL, SQLite, SQLAlchemy, FastAPI,
Pydantic, pytest, GitHub Actions and Docker.

### Project II — Data Analytics & Visualization

Development of an analytical layer built on top of the existing
data infrastructure.

The project will focus on exploratory data analysis, data
transformation, analytical pipelines, visualization and
an interactive dashboard.

**Planned technologies:** Pandas, Jupyter, Apache Airflow
and Streamlit.

### Project III — Machine Learning & AI

Development of a predictive modelling layer using the platform's
shared data infrastructure.

The project will focus on feature engineering, model training,
model evaluation and integration of predictive capabilities
with the existing API.

The detailed modelling approach and technology stack will
be determined during implementation.

## Platform Architecture

The following diagram illustrates the intended architecture
of the complete platform.

```mermaid
flowchart TD
    A["Shared Dataset"] --> B["Relational Database · SQLite"]
    B --> C["Project I — Data & API Engineering"]
    C --> D["REST API & Python SDK"]
    D --> E["Project II — Data Analytics & Visualization"]
    D --> F["Project III — Machine Learning & AI"]

    classDef engineering fill:#2563eb,color:#ffffff,stroke:#1d4ed8
    classDef analytics fill:#15803d,color:#ffffff,stroke:#166534
    classDef ml fill:#7c3aed,color:#ffffff,stroke:#6d28d9
    classDef shared fill:#475569,color:#ffffff,stroke:#334155

    class A,B shared
    class C,D engineering
    class E analytics
    class F ml
```

Project I provides the technological foundation for the
subsequent analytical and machine learning components.

The platform is developed within a single repository to
maintain consistency, reuse existing functionality and avoid
unnecessary duplication of data and business logic.

Projects II and III represent planned extensions of the
platform and are not yet implemented.

---

# Project I — Data & API Engineering

**Status: In progress**

Project I establishes the core data infrastructure of the
Fantasy Football Data Platform.

It demonstrates an end-to-end engineering workflow, from raw
CSV files to structured relational data storage, analytical
queries and API-based data access.

## Key Features

- CSV data ingestion into a relational SQLite database.
- SQLAlchemy ORM models and database relationships.
- Data retrieval and analytical queries.
- REST API built with FastAPI.
- Pydantic response schemas.
- Player filtering, pagination and query parameter validation.
- Interactive API documentation with Swagger UI and ReDoc.
- Automated database and API testing with pytest.
- Continuous integration with GitHub Actions.
- Docker-based application containerization.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SQL | Relational database design and querying |
| SQLite | Relational database |
| SQLAlchemy | Object-relational mapping and database queries |
| FastAPI | REST API development |
| Pydantic | Response validation and serialization |
| Uvicorn | ASGI server |
| pytest | Automated testing |
| OpenAPI | API specification and documentation |
| Git & GitHub | Version control |
| GitHub Actions | Continuous integration |
| Docker | Application containerization |

## Current Technical Architecture

```mermaid
flowchart TD
    A["CSV Data"] --> B["Data Ingestion"]
    B --> C["SQLite Database"]
    C --> D["SQLAlchemy ORM"]
    D --> E["CRUD & Analytical Queries"]
    E --> F["FastAPI & Pydantic"]
    F --> G["API Consumers"]
```

The current implementation provides structured access to
fantasy football data through a REST API.

The planned Python API Client / SDK will introduce a reusable
client-side abstraction for consuming the API and support
integration with subsequent platform components.

## Current Repository Structure

```text
fantasy-football-data-platform/
├── .github/
│   └── workflows/
│       └── ci.yml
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
├── .dockerignore
├── .gitignore
├── Dockerfile
├── LICENSE
├── README.md
└── requirements.txt
```

The repository currently reflects the implementation of
Project I. Dedicated modules and documentation for the
subsequent subprojects will be introduced as the platform
expands.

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

## Running with Docker

The application can alternatively be built and run using Docker
without configuring a local Python environment or initializing
the database manually.

Docker must be installed and running. Execute the following
commands from the root directory of the cloned repository.

### Build the Docker Image

```bash
docker build -t fantasy-football-api:0.1.0 .
```

The Docker image includes the Python runtime, application
dependencies, source code and dataset.

The SQLite database is automatically initialized and populated
with CSV data during the image build.

### Run the Container

```bash
docker run --rm --name fantasy-football-api -p 127.0.0.1:8000:8000 fantasy-football-api:0.1.0
```

Once the container is running, the interactive API documentation
is available at:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

To stop the container, press `Ctrl+C`.

The container is automatically removed when stopped, while
the Docker image remains available for subsequent runs.

Changes made to the database inside the container are not
persisted across container removal.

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

## Continuous Integration

The project uses GitHub Actions to automatically execute
the test suite on push and pull request events.

The CI workflow runs in an Ubuntu environment and performs
the following steps:

- Checks out the repository.
- Sets up Python 3.14.
- Installs project dependencies.
- Executes the automated test suite with pytest.

The workflow configuration is located in
`.github/workflows/ci.yml`.

---

# Development Roadmap

## Project I — Data & API Engineering

**Status: In progress**

- [x] Project structure and configuration
- [x] SQLite database and CSV data ingestion
- [x] SQLAlchemy ORM layer
- [x] CRUD operations and analytical queries
- [x] REST API development
- [x] Automated testing
- [x] OpenAPI documentation
- [x] Continuous integration
- [x] Docker containerization
- [ ] Python API Client / SDK
- [ ] SDK testing and documentation
- [ ] Dedicated project documentation
- [ ] Initial release

## Project II — Data Analytics & Visualization

**Status: Planned**

- [ ] Exploratory data analysis
- [ ] Data transformation
- [ ] Analytical pipelines
- [ ] Data visualization
- [ ] Interactive analytical dashboard
- [ ] Dedicated project documentation

## Project III — Machine Learning & AI

**Status: Planned**

- [ ] Feature engineering
- [ ] Predictive modelling
- [ ] Model training
- [ ] Model evaluation
- [ ] Model integration with the API
- [ ] Dedicated project documentation

The roadmap represents the intended direction of the platform.
Specific technologies, implementation details and project
boundaries may evolve during development.

---

## Project Status

The Fantasy Football Data Platform is under active development.

Project I — Data & API Engineering is currently being
finalized. Projects II and III will be developed on top of
the existing data infrastructure.

As the platform evolves, each subproject will receive
dedicated documentation, implementation modules and
individually presentable results.

## Acknowledgements

This project was loosely inspired by Ryan Day's book
*Interfejsy API w AI i Data Science. Programowanie
w Pythonie z użyciem FastAPI*.

While the book served as an initial learning resource,
the project structure and architecture were redesigned
from scratch. Implementation choices, functionality and
further development follow an independent direction.

Selected source materials are used with the author's permission.
