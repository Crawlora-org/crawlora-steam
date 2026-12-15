"""Typed Steam client for the Crawlora hosted API."""

from .platform import SteamClient, AsyncSteamClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SteamClient
AsyncClient = AsyncSteamClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Steam'
PLATFORM = 'steam'
CONTRACT_REVISION = 'sha256:938e2c676bd2774c86b7314b4d5b75eee04f4473b3469b62a6f3b8b7ce5525f3'

__all__ = [
    "SteamClient", "AsyncSteamClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
