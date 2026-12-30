
import httpx
import pytest

from src.fantasy_football_client import (
    FantasyFootballClient,
    FantasyFootballClientError,
    APIConnectionError,
    APIResponseError
)


@pytest.fixture
def make_client():
    def factory(handler):
        client = FantasyFootballClient()
        client.close()

        client._client = httpx.Client(
            base_url="http://testserver",
            transport=httpx.MockTransport(handler)
        )

        return client

    return factory


# Client lifecycle

def test_client_lifecycle():
    with FantasyFootballClient() as client:
        assert isinstance(client, FantasyFootballClient)
        assert not client._client.is_closed

    assert client._client.is_closed


def test_client_closes_on_exception():
    client = FantasyFootballClient()

    with pytest.raises(ValueError):
        with client:
            raise ValueError("Test error")

    assert client._client.is_closed


# Endpoint mapping

@pytest.mark.parametrize(
    "method_name, args, expected_path, expected_params",
    [
        ("health_check", (), "/health", {}),
        (
            "get_players", (), "/players",
            {"limit": "20", "offset": "0"}
        ),
        ("get_player", (1,), "/players/1", {}),
        (
            "get_player_performances", (1,),
            "/players/1/performance", {}
        ),
        (
            "get_player_total_points", (1,),
            "/players/1/total-points", {}
        ),
        (
            "get_player_average_points", (1,),
            "/players/1/average-points", {}
        ),
        (
            "get_player_teams", (1,),
            "/players/1/teams", {}
        ),
        ("get_leagues", (), "/leagues", {}),
        ("get_league", (1,), "/leagues/1", {}),
        (
            "get_league_teams", (1,),
            "/leagues/1/teams", {}
        ),
        ("get_teams", (), "/teams", {}),
        ("get_team", (1,), "/teams/1", {}),
        (
            "get_team_players", (1,),
            "/teams/1/players", {}
        ),
        ("get_counts", (), "/analytics/counts", {}),
        (
            "get_players_by_position", (),
            "/analytics/players-by-position", {}
        ),
        (
            "get_average_points_by_position", (),
            "/analytics/average-points-by-position", {}
        ),
        (
            "get_top_players", (),
            "/analytics/top-players", {"limit": "10"}
        ),
    ]
)
def test_endpoint_mapping(
    make_client,
    method_name,
    args,
    expected_path,
    expected_params
):
    def handler(request):
        assert request.method == "GET"
        assert request.url.path == expected_path
        assert dict(request.url.params) == expected_params

        return httpx.Response(200, json={"status": "ok"})

    with make_client(handler) as client:
        method = getattr(client, method_name)
        result = method(*args)

        assert result == {"status": "ok"}


# Filtering and pagination

def test_get_players_with_filters(make_client):
    def handler(request):
        assert request.url.path == "/players"
        assert dict(request.url.params) == {
            "position": "QB",
            "limit": "5",
            "offset": "10"
        }

        return httpx.Response(
            200,
            json=[{"player_id": 1, "position": "QB"}]
        )

    with make_client(handler) as client:
        result = client.get_players(
            position="QB",
            limit=5,
            offset=10
        )

        assert result == [
            {"player_id": 1, "position": "QB"}
        ]


def test_get_top_players_with_limit(make_client):
    def handler(request):
        assert request.url.path == "/analytics/top-players"
        assert request.url.params["limit"] == "3"

        return httpx.Response(200, json=[])

    with make_client(handler) as client:
        assert client.get_top_players(limit=3) == []


# HTTP response errors

@pytest.mark.parametrize("status_code", [404, 422, 500])
def test_http_response_error(make_client, status_code):
    def handler(request):
        return httpx.Response(
            status_code,
            json={"detail": "API error"}
        )

    with make_client(handler) as client:
        with pytest.raises(APIResponseError):
            client.get_player(1)


# Connection errors

def test_connection_error(make_client):
    def handler(request):
        raise httpx.ConnectError(
            "Connection failed",
            request=request
        )

    with make_client(handler) as client:
        with pytest.raises(APIConnectionError):
            client.health_check()


def test_timeout_error(make_client):
    def handler(request):
        raise httpx.ReadTimeout(
            "Request timed out",
            request=request
        )

    with make_client(handler) as client:
        with pytest.raises(APIConnectionError):
            client.health_check()


# Invalid JSON response

def test_invalid_json_response(make_client):
    def handler(request):
        return httpx.Response(
            200,
            text="Invalid JSON"
        )

    with make_client(handler) as client:
        with pytest.raises(
            APIResponseError,
            match="Invalid JSON response"
        ):
            client.health_check()


# Exception hierarchy

def test_exception_hierarchy():
    assert issubclass(
        APIConnectionError,
        FantasyFootballClientError
    )

    assert issubclass(
        APIResponseError,
        FantasyFootballClientError
    )
