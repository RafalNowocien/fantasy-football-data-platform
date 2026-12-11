from sqlalchemy import select, func
from sqlalchemy.orm import Session
from src.fantasy_football.models import Player, Performance, League, Team

# Player queries

def get_player(
    session: Session, 
    player_id: int
) -> Player | None:
    return session.get(Player, player_id)
    
def get_players(
    session: Session,
    limit: int = 20,
    offset: int = 0
) -> list[Player]:
    query = (
        select(Player)
        .order_by(Player.player_id)
        .limit(limit)
        .offset(offset)
    )
    return session.scalars(query).all()

def get_players_by_position(
    session: Session, 
    position: str, 
    limit: int = 20, 
    offset: int = 0
) -> list[Player]:
    query = (
        select(Player)
        .where(Player.position == position)
        .order_by(Player.player_id)
        .limit(limit)
        .offset(offset)
    )
    return session.scalars(query).all()

def get_player_performances(
    session: Session, 
    player_id: int
) -> list[Performance]:
    query = (
        select(Performance)
        .where(Performance.player_id == player_id)
        .order_by(Performance.week_number)
    )
    return session.scalars(query).all()

def get_player_total_points(
    session: Session, 
    player_id: int
) -> float | None:
    query = (
        select(func.sum(Performance.fantasy_points))
        .where(Performance.player_id == player_id)
    )
    return session.scalar(query)

# League queries

def get_league(
    session: Session, 
    league_id: int
) -> League | None:
    return session.get(League, league_id)

def get_leagues(session: Session) -> list[League]:
    query = select(League)
    return session.scalars(query).all()

# Team queries

def get_team(
    session: Session, 
    team_id: int
) -> Team | None:
    return session.get(Team, team_id)

def get_teams(session: Session) -> list[Team]:
    query = select(Team)
    return session.scalars(query).all()

def get_teams_by_league(
    session: Session, 
    league_id: int
) -> list[Team]:
    query = (
        select(Team)
        .where(Team.league_id == league_id)
    )
    return session.scalars(query).all()

# Team - player relationship queries

def get_team_players(
    session: Session, 
    team_id: int
) -> list[Player]:
    query = (
        select(Player)
        .where(Player.teams.any(Team.team_id == team_id))
    )
    return session.scalars(query).all()

def get_player_teams(
    session: Session, 
    player_id: int
) -> list[Team]:
    query = (
        select(Team)
        .where(Team.players.any(Player.player_id == player_id))
    )
    return session.scalars(query).all()

# Analytical queries

def get_player_count(session: Session) -> int:
    query = select(func.count(Player.player_id))
    return session.scalar(query)

def get_team_count(session: Session) -> int:
    query = select(func.count(Team.team_id))
    return session.scalar(query)

def get_league_count(session: Session) -> int:
    query = select(func.count(League.league_id))
    return session.scalar(query)

def get_player_average_points(
    session: Session, 
    player_id: int
) -> float | None:
    query = (
        select(func.avg(Performance.fantasy_points))
        .where(Performance.player_id == player_id)
    )
    return session.scalar(query)

def get_player_count_by_position(session: Session) -> dict[str, int]:
    query = (
        select(Player.position, func.count(Player.player_id))
        .group_by(Player.position)
    )
    return dict(session.execute(query).all())

def get_player_average_points_by_position(session: Session) -> dict[str, float]:
    query = (
        select(Player.position, func.avg(Performance.fantasy_points))
        .select_from(Player)
        .join(Performance, Player.player_id == Performance.player_id)
        .group_by(Player.position)
    )
    return dict(session.execute(query).all())

def get_top_players(
    session: Session, 
    limit: int
) -> list[tuple[Player, float]]:
    query = (
        select(Player, func.sum(Performance.fantasy_points))
        .select_from(Player)
        .join(Performance, Player.player_id == Performance.player_id)
        .group_by(Performance.player_id)
        .order_by(func.sum(Performance.fantasy_points).desc())
        .limit(limit)
    )
    return [tuple(row) for row in session.execute(query).all()]