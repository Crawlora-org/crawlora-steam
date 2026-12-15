# Steam clients for Crawlora

Official Crawlora client packages for the hosted Steam API. Access 28 API endpoints covering store catalogue, app details, reviews, charts, community guides, and achievements from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Steam locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Steam or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/steam`](javascript/README.md)
- Python: [`crawlora-steam`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-steam`](go.mod)
- Ruby: [`crawlora-steam`](ruby/README.md)
- Java: [`net.crawlora:crawlora-steam:0.1.0`](java/README.md)
- PHP: [`crawlora/steam`](php/README.md)
- Rust: [`crawlora-steam`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 28 selected public Steam API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
