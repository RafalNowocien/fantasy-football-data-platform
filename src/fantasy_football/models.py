from sqlalchemy import Column, ForeignKey, Integer, String, Float, Date
from sqlalchemy.orm import relationship
from src.fantasy_football.database import Base

class Player(Base):
    __tablename__ = "player"

    player_id = Column(Integer, primary_key=True)
    gsis_id = Column(String)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    position = Column(String, nullable=False)
    last_changed_date = Column(Date, nullable=False)

    teams = relationship("Team", secondary="team_player", back_populates="players", viewonly=True)
    performances = relationship("Performance", back_populates="player")

class Performance(Base):
    __tablename__ = "performance"
    
    performance_id = Column(Integer, primary_key=True)
    week_number = Column(String, nullable=False)
    fantasy_points = Column(Float, nullable=False)
    last_changed_date = Column(Date, nullable=False)
    
    player_id = Column(Integer, ForeignKey("player.player_id"), nullable=False)
    player = relationship("Player", back_populates="performances")

class League(Base):
    __tablename__ = "league"

    league_id = Column(Integer, primary_key=True)
    league_name = Column(String, nullable=False)
    scoring_type = Column(String, nullable=False)
    last_changed_date = Column(Date, nullable=False)

    teams = relationship("Team", back_populates="league")

class Team(Base):
    __tablename__ = "team"

    team_id = Column(Integer, primary_key=True)
    team_name = Column(String, nullable=False)
    last_changed_date = Column(Date, nullable=False)

    league_id = Column(Integer, ForeignKey("league.league_id"), nullable=False)
    league = relationship("League", back_populates="teams")
    players = relationship("Player", secondary="team_player", back_populates="teams", viewonly=True)

class TeamPlayer(Base):
    __tablename__ = "team_player"

    team_id = Column(Integer, ForeignKey("team.team_id"), primary_key=True)
    player_id = Column(Integer, ForeignKey("player.player_id"), primary_key=True)
    last_changed_date = Column(Date, nullable=False)