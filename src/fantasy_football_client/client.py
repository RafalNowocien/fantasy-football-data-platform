from typing import Any, Self
from json import JSONDecodeError

import httpx

from .exceptions import APIConnectionError, APIResponseError


class FantasyFootballClient:

    # Client initialization

    def __init__(
        self,
        base_url: str = "http://127.0.0.1:8000",
        timeout: float = 10.0
    ):
        self._client = httpx.Client(
            base_url=base_url,
            timeout=timeout
        )

    # Client lifecycle management

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    # Internal HTTP request handling

    def _request(
        self,
        method: str,
        path: str,
        params: dict | None = None
    ) -> Any:
        try:
            response = self._client.request(
                method=method,
                url=path,
                params=params
            )

            response.raise_for_status()

        except httpx.RequestError as exc:
            raise APIConnectionError(str(exc)) from exc

        except httpx.HTTPStatusError as exc:
            raise APIResponseError(str(exc)) from exc

        try:
            return response.json()

        except (JSONDecodeError, UnicodeDecodeError) as exc:
            raise APIResponseError("Invalid JSON response") from exc

    # Health

    def health_check(self) -> Any:
        return self._request(
            method="GET",
            path="/health"
        )

    # Players

    def get_players(
        self,
        position: str | None = None,
        limit: int = 20,
        offset: int = 0
    ) -> Any:
        params: dict[str, str | int] = {
            "limit": limit,
            "offset": offset
        }

        if position is not None:
            params["position"] = position

        return self._request(
            method="GET",
            path="/players",
            params=params
        )

    def get_player(self, player_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/players/{player_id}"
        )

    def get_player_performances(self, player_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/players/{player_id}/performance"
        )

    def get_player_total_points(self, player_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/players/{player_id}/total-points"
        )

    def get_player_average_points(self, player_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/players/{player_id}/average-points"
        )

    def get_player_teams(self, player_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/players/{player_id}/teams"
        )

    # Leagues

    def get_leagues(self) -> Any:
        return self._request(
            method="GET",
            path="/leagues"
        )

    def get_league(self, league_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/leagues/{league_id}"
        )

    def get_league_teams(self, league_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/leagues/{league_id}/teams"
        )

    # Teams

    def get_teams(self) -> Any:
        return self._request(
            method="GET",
            path="/teams"
        )

    def get_team(self, team_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/teams/{team_id}"
        )

    def get_team_players(self, team_id: int) -> Any:
        return self._request(
            method="GET",
            path=f"/teams/{team_id}/players"
        )

    # Analytics

    def get_counts(self) -> Any:
        return self._request(
            method="GET",
            path="/analytics/counts"
        )

    def get_players_by_position(self) -> Any:
        return self._request(
            method="GET",
            path="/analytics/players-by-position"
        )

    def get_average_points_by_position(self) -> Any:
        return self._request(
            method="GET",
            path="/analytics/average-points-by-position"
        )

    def get_top_players(self, limit: int = 10) -> Any:
        return self._request(
            method="GET",
            path="/analytics/top-players",
            params={"limit": limit}
        )
