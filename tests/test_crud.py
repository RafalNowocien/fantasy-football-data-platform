import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from src.fantasy_football.database import Base
from src.fantasy_football import models, crud
from datetime import date

# In-memory test database configuration
engine = create_engine("sqlite:///:memory:")

# Enable SQLite foreign key enforcement
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    dbapi_connection.execute("PRAGMA foreign_keys = ON")

# Test session factory configuration
TestingSessionLocal = sessionmaker(
    autoflush=False, 
    autocommit=False,
    bind=engine
)

# Set up and tear down the database for each test
@pytest.fixture
def session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

# Populate the test database with sample data
@pytest.fixture
def populated_session(session):
    changed_date = date(2023, 1, 1)

    players = [
        models.Player(
            player_id=1,
            first_name="John",
            last_name="Smith",
            position="QB",
            last_changed_date=changed_date
        ),
        models.Player(
            player_id=2,
            first_name="James",
            last_name="Brown",
            position="WR",
            last_changed_date=changed_date
        ),
        models.Player(
            player_id=3,
            first_name="Michael",
            last_name="Wilson",
            position="QB",
            last_changed_date=changed_date
        ),
        models.Player(
            player_id=67,
            first_name="Jan",
            last_name="Zagloba",
            position="WR",
            last_changed_date=changed_date
            )
    ]

    session.add_all(players)
    session.flush()

    performances = [
        models.Performance(
            performance_id=1,
            player_id=1,
            week_number="202301",
            fantasy_points=20.0,
            last_changed_date=changed_date
        ),
        models.Performance(
            performance_id=2,
            player_id=1,
            week_number="202302",
            fantasy_points=30.0,
            last_changed_date=changed_date
        ),
        models.Performance(
            performance_id=3,
            player_id=2,
            week_number="202301",
            fantasy_points=10.0,
            last_changed_date=changed_date
        ),
        models.Performance(
            performance_id=4,
            player_id=3,
            week_number="202301",
            fantasy_points=40.0,
            last_changed_date=changed_date
        )
    ]

    session.add_all(performances)
    session.commit()

    return session

def test_get_player_count_empty(session):
    assert crud.get_player_count(session) == 0

def test_get_player_count_with_data(populated_session):
    assert crud.get_player_count(populated_session) == 4

def test_get_players_by_position(populated_session):
    players = crud.get_players_by_position(populated_session, 'QB')
    assert len(players) == 2
    assert all((player.position == 'QB') for player in players)

def test_get_player_total_points(populated_session):
    assert crud.get_player_total_points(populated_session, 1) == 50

def test_get_player_average_points_by_position(populated_session):
    points = crud.get_player_average_points_by_position(populated_session)
    assert points == {"QB": 30.0, "WR": 10.0}

def test_get_top_players(populated_session):
    players = crud.get_top_players(populated_session, 2)
    assert [(player.player_id, points) for player, points in players] == [(1, 50.0), (3, 40.0)]

def test_get_player_not_found(populated_session):
    assert crud.get_player(populated_session, 999) is None

def test_get_player_total_points_no_performances(populated_session):
    assert crud.get_player_total_points(populated_session, 67) is None