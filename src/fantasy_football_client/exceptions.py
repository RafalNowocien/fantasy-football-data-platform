class FantasyFootballClientError(Exception):
    pass


class APIConnectionError(FantasyFootballClientError):
    pass


class APIResponseError(FantasyFootballClientError):
    pass