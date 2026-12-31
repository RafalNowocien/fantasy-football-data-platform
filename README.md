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
| [I — Data & API Engineering](docs/data-api-engineering/README.md) | Relational databases, data ingestion, REST API, testing, CI, Docker and Python SDK | Completed |
| II — Data Analytics & Visualization | Exploratory data analysis, analytical pipelines and interactive dashboards | Planned |
| III — Machine Learning & AI | Predictive modelling, model evaluation and API integration | Planned |

### Project I — Data & API Engineering

**Completed — December 31, 2026 · [v1.0.0](https://github.com/RafalNowocien/fantasy-football-data-platform/releases/tag/v1.0.0)**

Development of the platform's core data infrastructure and
programmatic data access layer.

The project covers relational database design, CSV data ingestion,
object-relational mapping, REST API development, automated testing,
continuous integration, containerization and a dedicated Python
API Client / SDK.

**Core technologies:** Python, SQL, SQLite, SQLAlchemy, FastAPI,
Pydantic, HTTPX, pytest, GitHub Actions and Docker.

| Database tables | Records | REST endpoints | SDK endpoint methods | Automated tests |
|---:|---:|---:|---:|---:|
| 5 | 18,489 | 17 | 17 | 44 |

[Read the full technical documentation](docs/data-api-engineering/README.md)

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

## Quick Start

With Docker installed and running:

```bash
git clone https://github.com/RafalNowocien/fantasy-football-data-platform.git
cd fantasy-football-data-platform
git checkout v1.0.0
docker build -t fantasy-football-api:1.0.0 .
docker run --rm --name fantasy-football-api -p 127.0.0.1:8000:8000 fantasy-football-api:1.0.0
```

Open [Swagger UI](http://127.0.0.1:8000/docs) to explore the API.
For local Python setup, SDK examples, database design and testing, see the [Project I documentation](docs/data-api-engineering/README.md).

## Development Roadmap

### Project II — Data Analytics & Visualization

**Status: Planned**

- [ ] Exploratory data analysis
- [ ] Data transformation
- [ ] Analytical pipelines
- [ ] Data visualization
- [ ] Interactive analytical dashboard
- [ ] Dedicated project documentation

### Project III — Machine Learning & AI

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


## License

See [LICENSE](LICENSE).

## Acknowledgements

This project was loosely inspired by Ryan Day's book
*Interfejsy API w AI i Data Science. Programowanie
w Pythonie z użyciem FastAPI*.

While the book served as an initial learning resource,
the project structure and architecture were redesigned
from scratch. Implementation choices, functionality and
further development follow an independent direction.

Selected source materials are used with the author's permission.
