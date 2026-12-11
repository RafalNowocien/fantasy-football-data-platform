# Health check 

def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {'status': 'ok'}

def test_get_player(client):
    response = client.get("/players/1")
    assert response.status_code == 200
    assert response.json()['player_id'] == 1

def test_get_player_not_found(client):
    response = client.get("/players/999")
    assert response.status_code == 404

def test_get_players_pagination(client):
    response = client.get("/players?limit=2&offset=1")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]['player_id'] == 2
    assert response.json()[1]['player_id'] == 3

def test_get_players_by_position(client):
    response = client.get("/players?position=QB")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]['position'] == 'QB'
    assert response.json()[1]['position'] == 'QB'

def test_invalid_limit(client):
    response = client.get("/players?limit=0")
    assert response.status_code == 422

def test_invalid_offset(client):
    response = client.get("/players?offset=-1")
    assert response.status_code == 422

def test_get_top_players(client):
    response = client.get("/analytics/top-players?limit=2")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]['player_id'] == 1
    assert response.json()[1]['player_id'] == 3
    assert response.json()[0]['total_points'] == 50
    assert response.json()[1]['total_points'] == 40
