from pydantic import BaseModel, ConfigDict

class PlayerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    player_id: int
    first_name: str
    last_name: str
    position: str

class LeagueResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    league_id: int
    league_name: str
    scoring_type: str

class TeamResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    team_id: int
    team_name: str
    league_id: int

class PerformanceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    performance_id: int
    player_id: int
    week_number: str
    fantasy_points: float

class PlayerTotalPointsResponse(BaseModel):

    player_id: int
    total_points: float | None

class PlayerAveragePointResponse(BaseModel):

    player_id: int
    average_points: float | None

class CountsResponse(BaseModel):

    player_count: int
    team_count: int
    league_count: int

class TopPlayerResponse(BaseModel):

    player_id: int
    first_name: str
    last_name: str
    total_points: float