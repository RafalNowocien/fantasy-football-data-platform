from src.fantasy_football import crud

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