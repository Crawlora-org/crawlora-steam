import os

from crawlora_steam import SteamClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SteamClient(api_key=api_key) as client:
    search = client.search(term='Counter-Strike 2')
    print('search', search)
    guides = client.guides(appid='730')
    print('guides', guides)
