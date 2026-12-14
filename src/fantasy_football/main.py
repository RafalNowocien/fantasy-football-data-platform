from fastapi import FastAPI, Depends, HTTPException, Query, Path
from src.fantasy_football.database import SessionLocal
from src.fantasy_football import crud
from src.fantasy_football.models import Player
from src.fantasy_football.schemas import (
    PlayerResponse, 
    LeagueResponse, 
    TeamResponse, 
    PerformanceResponse, 
    PlayerTotalPointsResponse, 
    PlayerAveragePointResponse, 
    CountsResponse, 
    TopPlayerResponse
)

app = FastAPI(
    title="Fantasy Football Data Platform API",
    description=(
        "A REST API providing access to fantasy football data, "
        "including players, teams, leagues, performance "
        "statistics and analytical insights."
    ),
    version="0.1.0"
)

# Health check endpoint

@app.get(
    "/health", 
    tags=["Health"],
    summary="Check API health",
    description="Checks whether the API is running and responding to requests."
)
def health_check():
    return {'status': 'ok'}

# Database session dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Player endpoints

@app.get(
    "/players", 
    response_model=list[PlayerResponse], 
    tags=["Players"],
    summary="Get players",
    description="Returns a paginated list of players with optional filtering by position."
)
def read_players(
    db=Depends(get_db), 
    position: str | None = Query(default=None, description="Filter players by position (e.g. QB, WR, RB)."),
    limit: int = Query(default=20, ge=1, le=100, description="Maximum number of players to return."),
    offset: int = Query(default=0, ge=0, description="Number of players to skip before returning results.")
):
    if position is None:
        return crud.get_players(db, limit, offset)
    return crud.get_players_by_position(db, position, limit, offset)

@app.get(
    "/players/{player_id}", 
    response_model=PlayerResponse, 
    tags=["Players"],
    summary="Get player by ID",
    description="Returns information about a specific player.",
    responses={404: {"description": "Player not found"}}
)
def read_player(
    player_id: int = Path(description="Unique player identifier."), 
    db=Depends(get_db),
):
    player = crud.get_player(db, player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")
    return player

@app.get(
    "/players/{player_id}/performance", 
    response_model=list[PerformanceResponse], 
    tags=["Players"],
    summary="Get player performance",
    description="Returns weekly fantasy football performance records for a specific player.",
    responses={404: {"description": "Player not found"}}
)
def read_player_performances(
    player_id: int = Path(description="Unique player identifier."), 
    db=Depends(get_db)
):
    if crud.get_player(db, player_id) is None:
        raise HTTPException(status_code=404, detail="Player not found")
    return crud.get_player_performances(db, player_id)
    
@app.get(
    "/players/{player_id}/total-points", 
    response_model=PlayerTotalPointsResponse, 
    tags=["Players"],
    summary="Get player total points",
    description="Returns the total fantasy points accumulated by a specific player.",
    responses={404: {"description": "Player not found"}}
)
def read_player_total_points(
    player_id: int = Path(description="Unique player identifier."), 
    db=Depends(get_db)
):
    if crud.get_player(db, player_id) is None:
        raise HTTPException(status_code=404, detail="Player not found")
    points = crud.get_player_total_points(db, player_id)
    return {
        "player_id": player_id, 
        "total_points": points
    }

@app.get(
    "/players/{player_id}/average-points", 
    response_model=PlayerAveragePointResponse, 
    tags=["Players"],
    summary="Get player average points",
    description="Returns the average fantasy points per recorded performance for a specific player.",
    responses={404: {"description": "Player not found"}}
)
def read_player_average_points(
    player_id: int = Path(description="Unique player identifier."), 
    db=Depends(get_db)
):
    if crud.get_player(db, player_id) is None:
        raise HTTPException(status_code=404, detail="Player not found")
    avg = crud.get_player_average_points(db, player_id)
    if avg is not None:
        avg = round(avg, 2)
    return {
        "player_id": player_id, 
        "average_points": avg
    }

@app.get(
    "/players/{player_id}/teams", 
    response_model=list[TeamResponse], 
    tags=["Players"],
    summary="Get player teams",
    description="Returns all teams associated with a specific player.",
    responses={404: {"description": "Player not found"}}
)
def read_player_teams(
    player_id: int = Path(description="Unique player identifier."), 
    db=Depends(get_db)
):
    player = crud.get_player(db, player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")
    return crud.get_player_teams(db, player_id)

# League endpoints

@app.get(
    "/leagues", 
    response_model=list[LeagueResponse], 
    tags=["Leagues"],
    summary="Get leagues",
    description="Returns a list of all available fantasy football leagues."
)
def read_leagues(db=Depends(get_db)):
    return crud.get_leagues(db)

@app.get(
    "/leagues/{league_id}", 
    response_model=LeagueResponse, 
    tags=["Leagues"],
    summary="Get league by ID",
    description="Returns information about a specific league.",
    responses={404: {"description": "League not found"}}
)
def read_league(
    league_id: int = Path(description="Unique league identifier."), 
    db=Depends(get_db)
):
    league = crud.get_league(db, league_id)
    if league is None:
        raise HTTPException(status_code=404, detail="League not found")
    return league

@app.get(
    "/leagues/{league_id}/teams", 
    response_model=list[TeamResponse], 
    tags=["Leagues"],
    summary="Get league teams",
    description="Returns all teams belonging to a specific league.",
    responses={404: {"description": "League not found"}}
)
def read_teams_by_league(
    league_id: int = Path(description="Unique league identifier."), 
    db=Depends(get_db)
):
    if crud.get_league(db, league_id) is None:
        raise HTTPException(status_code=404, detail="League not found")
    return crud.get_teams_by_league(db, league_id)

# Team endpoints

@app.get(
    "/teams", 
    response_model=list[TeamResponse], 
    tags=["Teams"],
    summary="Get teams",
    description="Returns a list of all available fantasy football teams."
)
def read_teams(db=Depends(get_db)):
    return crud.get_teams(db)

@app.get(
    "/teams/{team_id}", 
    response_model=TeamResponse, 
    tags=["Teams"],
    summary="Get team by ID",
    description="Returns information about a specific team.",
    responses={404: {"description": "Team not found"}}
)
def read_team(
    team_id: int = Path(description="Unique team identifier."), 
    db=Depends(get_db)
):
    team = crud.get_team(db, team_id)
    if team is None:
        raise HTTPException(status_code=404, detail="Team not found")
    return team

@app.get(
    "/teams/{team_id}/players", 
    response_model=list[PlayerResponse], 
    tags=["Teams"],
    summary="Get team players",
    description="Returns all players associated with a specific team.",
    responses={404: {"description": "Team not found"}}
)
def read_team_players(
    team_id: int = Path(description="Unique team identifier."), 
    db=Depends(get_db)
):
    team = crud.get_team(db, team_id)
    if team is None:
        raise HTTPException(status_code=404, detail="Team not found")
    return crud.get_team_players(db, team_id)

# Analytical endpoints

@app.get(
    "/analytics/counts", 
    response_model=CountsResponse, 
    tags=["Analytics"],
    summary="Get entity counts",
    description="Returns the total number of players, teams and leagues in the database."
)
def read_counts(db=Depends(get_db)):
    player_count = crud.get_player_count(db)
    team_count = crud.get_team_count(db)
    league_count = crud.get_league_count(db)
    return {
        "player_count": player_count,
        "team_count": team_count,
        "league_count": league_count
    }

@app.get(
    "/analytics/players-by-position", 
    response_model=dict[str, int], 
    tags=["Analytics"],
    summary="Get player counts by position",
    description="Returns the number of players grouped by position."
)
def read_players_by_position(db=Depends(get_db)):
    return crud.get_player_count_by_position(db)

@app.get(
    "/analytics/average-points-by-position", 
    response_model=dict[str, float], 
    tags=["Analytics"],
    summary="Get average points by position",
    description="Returns average fantasy points per performance, grouped by player position."
)
def read_average_points_by_position(db=Depends(get_db)):
    return crud.get_player_average_points_by_position(db)

@app.get(
    "/analytics/top-players", 
    response_model=list[TopPlayerResponse], 
    tags=["Analytics"],
    summary="Get top players",
    description="Returns players ranked by total fantasy points in descending order, with a configurable result limit."
)
def read_top_players(
    limit: int = Query(default=10, ge=1, le=100), 
    db=Depends(get_db)
):
    top_players = crud.get_top_players(db, limit)
    return [
        {
            "player_id": row[0].player_id,
            "first_name": row[0].first_name,
            "last_name": row[0].last_name,
            "total_points": row[1]
        } 
        for row in top_players
    ]