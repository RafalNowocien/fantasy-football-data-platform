from fastapi import FastAPI, Depends, HTTPException, Query
from src.fantasy_football.database import SessionLocal
from src.fantasy_football import crud
from src.fantasy_football.models import Player

app = FastAPI()

# Health check endpoint

@app.get("/health")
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

@app.get("/players")
def read_players(db = Depends(get_db), position: str | None = None):
    if position is None:
        return crud.get_players(db)
    return crud.get_players_by_position(db, position)

@app.get("/players/{player_id}")
def read_player(player_id: int, db = Depends(get_db)):
    player = crud.get_player(db, player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")
    return player

@app.get("/players/{player_id}/performance")
def read_player_performances(player_id: int, db = Depends(get_db)):
    if crud.get_player(db, player_id) is None:
        raise HTTPException(status_code=404, detail="Player not found")
    return crud.get_player_performances(db, player_id)
    
@app.get("/players/{player_id}/total-points")
def read_player_total_points(player_id: int, db = Depends(get_db)):
    if crud.get_player(db, player_id) is None:
        raise HTTPException(status_code=404, detail="Player not found")
    points = crud.get_player_total_points(db, player_id)
    return {"player_id": player_id, 
            "total_points": points}

@app.get("/players/{player_id}/average-points")
def read_player_average_points(player_id: int, db = Depends(get_db)):
    if crud.get_player(db, player_id) is None:
        raise HTTPException(status_code=404, detail="Player not found")
    avg = crud.get_player_average_points(db, player_id)
    if avg is not None:
        avg = round(avg, 2)
    return {"player_id": player_id, 
        "average_points": avg}

@app.get("/players/{player_id}/teams")
def read_player_teams(player_id: int, db = Depends(get_db)):
    player = crud.get_player(db, player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")
    return crud.get_player_teams(db, player_id)

# League endpoints

@app.get("/leagues")
def read_leagues(db = Depends(get_db)):
    return crud.get_leagues(db)

@app.get("/leagues/{league_id}")
def read_league(league_id: int, db = Depends(get_db)):
    league = crud.get_league(db, league_id)
    if league is None:
        raise HTTPException(status_code=404, detail="League not found")
    return league

@app.get("/leagues/{league_id}/teams")
def read_teams_by_league(league_id: int, db = Depends(get_db)):
    if crud.get_league(db, league_id) is None:
        raise HTTPException(status_code=404, detail="League not found")
    return crud.get_teams_by_league(db, league_id)

# Team endpoints

@app.get("/teams")
def read_teams(db = Depends(get_db)):
    return crud.get_teams(db)

@app.get("/teams/{team_id}")
def read_team(team_id: int, db = Depends(get_db)):
    team = crud.get_team(db, team_id)
    if team is None:
        raise HTTPException(status_code=404, detail="Team not found")
    return team

@app.get("/teams/{team_id}/players")
def read_team_players(team_id: int, db = Depends(get_db)):
    team = crud.get_team(db, team_id)
    if team is None:
        raise HTTPException(status_code=404, detail="Team not found")
    return crud.get_team_players(db, team_id)

# Analytical endpoints

@app.get("/analytics/counts")
def read_counts(db = Depends(get_db)):
    player_count = crud.get_player_count(db)
    team_count = crud.get_team_count(db)
    league_count = crud.get_league_count(db)
    return {"player_count": player_count,
            "team_count": team_count,
            "league_count": league_count}

@app.get("/analytics/players-by-position")
def read_players_by_position(db = Depends(get_db)):
    return crud.get_player_count_by_position(db)

@app.get("/analytics/average-points-by-position")
def read_average_points_by_position(db = Depends(get_db)):
    return crud.get_player_average_points_by_position(db)

@app.get("/analytics/top-players")
def read_top_players(limit: int = Query(default=10, ge=1, le=100), db = Depends(get_db)):
    top_players = crud.get_top_players(db, limit)
    return [{"player_id": row[0].player_id,
    "first_name": row[0].first_name,
    "last_name": row[0].last_name,
    "total_points": row[1]
    } for row in top_players
    ]