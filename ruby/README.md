# Crawlora Steam API client for Ruby (`crawlora-steam`)

This Ruby gem calls Crawlora's hosted Steam API at `https://api.crawlora.net/api/v1`. It exposes 28 endpoints covering store catalogue, app details, reviews, charts, community guides, and achievements; it does not call or scrape Steam directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-pricing)

## Install

```ruby
gem "crawlora-steam"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/steam"

client = Crawlora::Steam::Client.new
result = client.request("steam-search", JSON.parse("{\"term\": \"Counter-Strike 2\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 28 API operations.

```ruby
client = Crawlora::Steam::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Steam API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-steam/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/steam/achievements` | `steam-achievements` | Get global achievement completion percentages for a Steam app |
| `GET` | `/steam/app` | `steam-app` | Get Steam store details for an app |
| `GET` | `/steam/category/{slug}` | `steam-category` | Browse a store category (tag) with weighted community tags |
| `GET` | `/steam/charts/concurrent` | `steam-charts-concurrent` | Get Steam's live games-by-concurrent-players leaderboard |
| `GET` | `/steam/charts/most-played` | `steam-charts-most-played` | Get Steam's weekly most-played games chart |
| `GET` | `/steam/charts/top-releases` | `steam-charts-top-releases` | Get Steam's monthly best-new-releases index |
| `GET` | `/steam/community-recommendations` | `steam-community-recommendations` | Get the store's community-recommended reviews feed |
| `GET` | `/steam/featured` | `steam-featured` | Get the Steam store featured capsules |
| `GET` | `/steam/featured-categories` | `steam-featured-categories` | Get Steam top sellers, new releases, specials and coming soon |
| `GET` | `/steam/guides` | `steam-guides` | Browse public Steam Community Guides |
| `GET` | `/steam/guides/authors/{profile}` | `steam-guides-author` | Browse public guides on a Steam profile |
| `GET` | `/steam/guides/authors/{profile}/discovery` | `steam-guides-author-discovery` | Discover profile Guides views and game filters |
| `GET` | `/steam/guides/discovery` | `steam-guides-discovery` | Discover Steam Community Guides filters |
| `GET` | `/steam/guides/featured` | `steam-guides-featured` | List featured Steam Community Guides |
| `GET` | `/steam/guides/{id}` | `steam-guide` | Get a public Steam Community Guide |
| `GET` | `/steam/guides/{id}/comments` | `steam-guide-comments` | List public comments on a Steam Community Guide |
| `GET` | `/steam/items` | `steam-items` | Resolve a batch of app ids to store items with weighted tags |
| `GET` | `/steam/news` | `steam-news` | Get recent news posts for a Steam app |
| `GET` | `/steam/package` | `steam-package` | Get Steam store details for a package |
| `GET` | `/steam/players` | `steam-players` | Get the current concurrent-player count for a Steam app |
| `GET` | `/steam/reviews` | `steam-reviews` | List reviews for a Steam app |
| `GET` | `/steam/reviews/histogram` | `steam-reviews-histogram` | Get the review up/down histogram for a Steam app |
| `GET` | `/steam/search` | `steam-search` | Search the Steam store by title |
| `GET` | `/steam/search/results` | `steam-search-results` | Faceted, paginated Steam store search |
| `GET` | `/steam/steamspy` | `steam-steamspy` | Get SteamSpy third-party ownership and playtime estimates |
| `GET` | `/steam/tags` | `steam-tags` | Browse the Steam store by community tag and store facets |
| `GET` | `/steam/tags/list` | `steam-tags-list` | List Steam community tag ids and names |
| `GET` | `/steam/top-sellers` | `steam-top-sellers` | Get Steam's weekly top-sellers chart for a country |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-steam) for account setup, the API operation reference, and release history.
