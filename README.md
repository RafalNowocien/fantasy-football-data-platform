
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
| I — Data & API Engineering | Relational databases, data ingestion, REST API, testing, CI, Docker and Python SDK | Completed |
| II — Data Analytics & Visualization | Exploratory data analysis, analytical pipelines and interactive dashboards | Planned |
| III — Machine Learning & AI | Predictive modelling, model evaluation and API integration | Planned |

### Project I — Data & API Engineering

Development of the platform's core data infrastructure and
programmatic data access layer.

The project covers relational database design, CSV data ingestion,
object-relational mapping, REST API development, automated testing,
continuous integration, containerization and a dedicated Python
API Client / SDK.

**Core technologies:** Python, SQL, SQLite, SQLAlchemy, FastAPI,
Pydantic, HTTPX, pytest, GitHub Actions and Docker.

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

**Status: Completed — v1.0.0**

Project I establishes the core data infrastructure of the
Fantasy Football Data Platform.

It demonstrates an end-to-end engineering workflow, from raw
CSV files to structured relational data storage, analytical
queries, REST API development and programmatic data access
through a dedicated Python SDK.

## Key Features

- CSV data ingestion into a relational SQLite database.
- SQLAlchemy ORM models and database relationships.
- Data retrieval and analytical queries.
- REST API built with FastAPI.
- 17 REST API endpoints.
- Pydantic response schemas.
- Player filtering, pagination and query parameter validation.
- Interactive API documentation with Swagger UI and ReDoc.
- Dedicated Python API Client / SDK built with HTTPX.
- Centralized HTTP request handling.
- Custom SDK exception hierarchy.
- Context manager support for automatic resource cleanup.
- SDK methods covering all 17 API endpoints.
- 44 automated tests covering database queries, API and SDK.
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
| HTTPX | HTTP communication and Python SDK |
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
    F --> G["REST API"]
    G --> H["Python SDK · HTTPX"]
    G --> I["Other HTTP Consumers"]
    H --> J["Python Applications & Notebooks"]
    G --> K["Swagger UI & ReDoc"]

    classDef data fill:#475569,color:#ffffff,stroke:#334155
    classDef backend fill:#2563eb,color:#ffffff,stroke:#1d4ed8
    classDef client fill:#0f766e,color:#ffffff,stroke:#115e59
    classDef consumer fill:#15803d,color:#ffffff,stroke:#166534

    class A,B,C data
    class D,E,F,G backend
    class H client
    class I,J,K consumer
```

The implementation provides structured access to fantasy
football data through a REST API and a reusable Python SDK.

The backend and SDK are implemented as separate Python
packages within the same repository.

The SDK communicates with the backend exclusively through
HTTP requests and does not directly access the database,
SQLAlchemy models or CRUD functions.

This separation allows the client and backend implementation
to evolve independently, provided that the public API
contract remains compatible.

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
│   ├── fantasy_football/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── data_ingestion.py
│   │   ├── models.py
│   │   ├── crud.py
│   │   ├── schemas.py
│   │   └── main.py
│   └── fantasy_football_client/
│       ├── __init__.py
│       ├── client.py
│       └── exceptions.py
├── tests/
│   ├── conftest.py
│   ├── test_crud.py
│   ├── test_api.py
│   └── test_client.py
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

```mermaid
erDiagram
    LEAGUE ||--o{ TEAM : contains
    PLAYER ||--o{ PERFORMANCE : records
    TEAM ||--o{ TEAM_PLAYER : contains
    PLAYER ||--o{ TEAM_PLAYER : belongs_to
```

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

Alternatively, on Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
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
python -m uvicorn src.fantasy_football.main:app --reload
```

Interactive API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI specification: http://127.0.0.1:8000/openapi.json

## Running with Docker

The application can alternatively be built and run using Docker
without configuring a local Python environment or initializing
the database manually.

Docker must be installed and running. Execute the following
commands from the root directory of the cloned repository.

### Build the Docker Image

```bash
docker build -t fantasy-football-api:1.0.0 .
```

The Docker image includes the Python runtime, application
dependencies, source code and dataset.

The SQLite database is automatically initialized and populated
with CSV data during the image build.

### Run the Container

```bash
docker run --rm --name fantasy-football-api -p 127.0.0.1:8000:8000 fantasy-football-api:1.0.0
```

Once the container is running, the interactive API documentation
is available at:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

The API can also be accessed using the Python SDK from a
separate Python environment with the required dependencies
installed.

To stop the container, press `Ctrl+C`.

The container is automatically removed when stopped, while
the Docker image remains available for subsequent runs.

Changes made to the database inside the container are not
persisted across container removal.

## REST API

The API exposes 17 read-only endpoints organized into
five functional categories.

### Health

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | API health check |

### Players

| Method | Endpoint | Description |
|---|---|---|
| GET | `/players` | Retrieve players with filtering and pagination |
| GET | `/players/{player_id}` | Retrieve a specific player |
| GET | `/players/{player_id}/performance` | Player performance records |
| GET | `/players/{player_id}/total-points` | Total fantasy points |
| GET | `/players/{player_id}/average-points` | Average fantasy points |
| GET | `/players/{player_id}/teams` | Player team memberships |

### Leagues

| Method | Endpoint | Description |
|---|---|---|
| GET | `/leagues` | Retrieve all leagues |
| GET | `/leagues/{league_id}` | Retrieve a specific league |
| GET | `/leagues/{league_id}/teams` | Retrieve teams belonging to a league |

### Teams

| Method | Endpoint | Description |
|---|---|---|
| GET | `/teams` | Retrieve all teams |
| GET | `/teams/{team_id}` | Retrieve a specific team |
| GET | `/teams/{team_id}/players` | Retrieve players associated with a team |

### Analytics

| Method | Endpoint | Description |
|---|---|---|
| GET | `/analytics/counts` | Database entity counts |
| GET | `/analytics/players-by-position` | Player distribution by position |
| GET | `/analytics/average-points-by-position` | Average points by position |
| GET | `/analytics/top-players` | Player rankings |

### Query Parameters

| Endpoint | Parameter | Default | Constraints |
|---|---|---|---|
| `/players` | `position` | None | Optional string |
| `/players` | `limit` | 20 | 1–100 |
| `/players` | `offset` | 0 | Greater than or equal to 0 |
| `/analytics/top-players` | `limit` | 10 | 1–100 |

### Example API Requests

Retrieve quarterbacks:

```http
GET /players?position=QB
```

Retrieve a paginated list of players:

```http
GET /players?limit=20&offset=0
```

Retrieve a specific player:

```http
GET /players/1001
```

Retrieve the ten highest-scoring players:

```http
GET /analytics/top-players?limit=10
```

## Python API Client / SDK

The platform includes a dedicated synchronous Python SDK
built with HTTPX.

The SDK provides a reusable programmatic interface for
consuming all available REST API endpoints without manually
constructing HTTP requests.

### SDK Features

- Configurable API base URL.
- Configurable HTTP timeout.
- Reusable HTTP client and connection pooling.
- Centralized HTTP request handling.
- Automatic JSON response decoding.
- Support for path and query parameters.
- Player filtering and pagination.
- Custom exception hierarchy.
- Context manager support.
- Automatic resource cleanup when leaving a context manager.
- Complete endpoint mapping.
- Independent automated testing using HTTPX MockTransport.

### SDK Architecture

```mermaid
flowchart TD
    A["Python Application"] --> B["FantasyFootballClient"]
    B --> C["Public SDK Methods"]
    C --> D["_request()"]
    D --> E["HTTPX Client"]
    E --> F["REST API"]
    F --> G["HTTP Response"]
    G --> H["Status & JSON Handling"]
    H --> I["Python Data Structures"]
    H --> J["Custom SDK Exceptions"]
```

The SDK separates its public interface from the internal
HTTP communication mechanism.

All public endpoint methods delegate HTTP communication,
status handling and JSON decoding to a centralized
internal request method.

### Basic Usage

With the API server running, execute the following Python
code from the repository root:

```python
from src.fantasy_football_client import FantasyFootballClient

with FantasyFootballClient() as client:
    health = client.health_check()
    counts = client.get_counts()
    players = client.get_players(limit=5)

    print(health)
    print(counts)
    print(players)
```

The context manager automatically closes the underlying
HTTP client when the block is exited, including when
an exception occurs.

### Custom Client Configuration

```python
from src.fantasy_football_client import FantasyFootballClient

with FantasyFootballClient(
    base_url="http://127.0.0.1:8000",
    timeout=15.0
) as client:
    print(client.health_check())
```

Default configuration:

| Parameter | Default |
|---|---|
| `base_url` | `http://127.0.0.1:8000` |
| `timeout` | 10.0 seconds |

### Filtering and Pagination

```python
with FantasyFootballClient() as client:
    quarterbacks = client.get_players(
        position="QB",
        limit=10,
        offset=0
    )

    print(quarterbacks)
```

### Player Data and Performance

```python
with FantasyFootballClient() as client:
    player = client.get_player(1001)
    performances = client.get_player_performances(1001)
    total_points = client.get_player_total_points(1001)
    average_points = client.get_player_average_points(1001)

    print(player)
    print(total_points)
    print(average_points)
```

### Analytical Queries

```python
with FantasyFootballClient() as client:
    distribution = client.get_players_by_position()
    average_points = client.get_average_points_by_position()
    top_players = client.get_top_players(limit=10)

    print(distribution)
    print(average_points)
    print(top_players)
```

### SDK Method Reference

| SDK Method | API Endpoint |
|---|---|
| `health_check()` | `/health` |
| `get_players(position=None, limit=20, offset=0)` | `/players` |
| `get_player(player_id)` | `/players/{player_id}` |
| `get_player_performances(player_id)` | `/players/{player_id}/performance` |
| `get_player_total_points(player_id)` | `/players/{player_id}/total-points` |
| `get_player_average_points(player_id)` | `/players/{player_id}/average-points` |
| `get_player_teams(player_id)` | `/players/{player_id}/teams` |
| `get_leagues()` | `/leagues` |
| `get_league(league_id)` | `/leagues/{league_id}` |
| `get_league_teams(league_id)` | `/leagues/{league_id}/teams` |
| `get_teams()` | `/teams` |
| `get_team(team_id)` | `/teams/{team_id}` |
| `get_team_players(team_id)` | `/teams/{team_id}/players` |
| `get_counts()` | `/analytics/counts` |
| `get_players_by_position()` | `/analytics/players-by-position` |
| `get_average_points_by_position()` | `/analytics/average-points-by-position` |
| `get_top_players(limit=10)` | `/analytics/top-players` |

The SDK returns decoded JSON as native Python data structures,
such as dictionaries and lists.

Response schema validation is performed by the backend.
The current SDK does not implement independent response
schema validation or strongly typed response models.

### Error Handling

The SDK defines a custom exception hierarchy to provide
a consistent public interface for communication and
response errors.

```text
FantasyFootballClientError
├── APIConnectionError
└── APIResponseError
```

| Exception | Description |
|---|---|
| `FantasyFootballClientError` | Base exception for custom SDK errors |
| `APIConnectionError` | Network, connection and timeout errors |
| `APIResponseError` | Unsuccessful HTTP statuses and invalid JSON responses |

Example:

```python
from src.fantasy_football_client import (
    FantasyFootballClient,
    APIConnectionError,
    APIResponseError
)

try:
    with FantasyFootballClient() as client:
        player = client.get_player(1001)
        print(player)

except APIConnectionError as exc:
    print(f"Connection error: {exc}")

except APIResponseError as exc:
    print(f"API response error: {exc}")
```

The SDK translates underlying HTTPX exceptions into its
own exception types while preserving the original cause
through Python exception chaining.

### Manual Resource Management

The SDK also supports explicit resource management
without a context manager.

```python
client = FantasyFootballClient()

try:
    print(client.get_counts())
finally:
    client.close()
```

Using a context manager is the recommended approach.

### SDK Distribution

The SDK is currently distributed as a source package
within the platform repository.

Standalone package distribution and publication to
a Python package registry are not part of the current
implementation.

## Automated Testing

The project includes 44 automated test cases covering
database queries, REST API functionality and SDK behavior.

| Test Category | Test Cases |
|---|---:|
| Database and analytical queries | 8 |
| REST API | 8 |
| Python SDK | 28 |
| **Total** | **44** |

### Database and API Testing

Database and API tests use an isolated in-memory SQLite
database and shared pytest fixtures, without modifying
the main application database.

The tests cover selected data retrieval operations,
analytical queries and REST API behavior.

### SDK Testing

SDK tests use HTTPX MockTransport to simulate HTTP
requests and responses without requiring a running
API server.

| SDK Test Category | Test Cases |
|---|---:|
| Endpoint mapping | 17 |
| Client lifecycle management | 2 |
| Filtering and pagination | 2 |
| HTTP response errors | 3 |
| Connection and timeout errors | 2 |
| Invalid JSON response | 1 |
| Exception hierarchy | 1 |
| **Total** | **28** |

The SDK test suite verifies HTTP methods, endpoint paths,
query parameters, response decoding, resource cleanup
and custom exception handling.

### Integration Smoke Testing

In addition to automated tests, the SDK has been manually
tested against a running FastAPI server connected to the
populated SQLite database.

The smoke test verified selected health, player, team,
league and analytical operations, including filtering
and result limits.

### Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run database and analytical query tests:

```bash
python -m pytest tests/test_crud.py -v
```

Run REST API tests:

```bash
python -m pytest tests/test_api.py -v
```

Run SDK tests:

```bash
python -m pytest tests/test_client.py -v
```

The latest local execution of the complete test suite
resulted in 44 passed test cases.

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

SDK tests are designed to run within the same CI workflow
without requiring an external API server.

---

# Development Roadmap

## Project I — Data & API Engineering

**Status: Completed — v1.0.0**

- [x] Project structure and configuration
- [x] SQLite database and CSV data ingestion
- [x] SQLAlchemy ORM layer
- [x] CRUD operations and analytical queries
- [x] REST API development
- [x] Automated database and API testing
- [x] OpenAPI documentation
- [x] Continuous integration
- [x] Docker containerization
- [x] Python API Client / SDK
- [x] SDK endpoint mapping
- [x] SDK exception handling
- [x] SDK lifecycle management
- [x] SDK automated testing
- [x] SDK integration smoke testing
- [x] Full local regression testing
- [x] SDK documentation
- [x] Project I technical documentation
- [x] Initial release — v1.0.0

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

Project I — Data & API Engineering is complete and represents
the first stable release (v1.0.0) of the Fantasy Football Data Platform.

Project II — Data Analytics & Visualization and Project III —
Machine Learning & AI remain planned as future development stages.

The implemented data infrastructure provides:

- 5 relational database tables.
- 18,489 database records.
- 17 REST API endpoints.
- 17 corresponding public SDK endpoint methods.
- 44 automated test cases.
- Continuous integration.
- Docker-based deployment.

Projects II and III will be developed on top of the
existing data infrastructure.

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