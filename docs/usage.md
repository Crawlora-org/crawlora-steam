# Steam API endpoint reference and client usage

This reference lists all 28 public Steam API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/steam`, `crawlora-steam`, and `crawlora-steam` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Steam locally; Crawlora is independent from and not endorsed by Steam or its owners.

The package tracks the public API contract revision `sha256:938e2c676bd2774c86b7314b4d5b75eee04f4473b3469b62a6f3b8b7ce5525f3` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `steam`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `achievements` | `achievements` | `steam.achievements` | `GET /steam/achievements` | `appid` (query, required) | Get global achievement completion percentages for a Steam app |
| `app` | `app` | `steam.app` | `GET /steam/app` | `appid` (query, required), `cc` (query, optional), `l` (query, optional), `filters` (query, optional) | Get Steam store details for an app |
| `category` | `category` | `steam.category` | `GET /steam/category/{slug}` | `slug` (path, required), `free` (query, optional), `released_only` (query, optional), `coming_soon_only` (query, optional), `start` (query, optional), `count` (query, optional), `cc` (query, optional), `l` (query, optional) | Browse a store category (tag) with weighted community tags |
| `chartsConcurrent` | `charts_concurrent` | `steam.charts_concurrent` | `GET /steam/charts/concurrent` | `enrich` (query, optional), `cc` (query, optional), `l` (query, optional) | Get Steam's live games-by-concurrent-players leaderboard |
| `chartsMostPlayed` | `charts_most_played` | `steam.charts_most_played` | `GET /steam/charts/most-played` | `enrich` (query, optional), `cc` (query, optional), `l` (query, optional) | Get Steam's weekly most-played games chart |
| `chartsTopReleases` | `charts_top_releases` | `steam.charts_top_releases` | `GET /steam/charts/top-releases` | — | Get Steam's monthly best-new-releases index |
| `communityRecommendations` | `community_recommendations` | `steam.community_recommendations` | `GET /steam/community-recommendations` | `review_filter` (query, optional; values: `helpful`, `recent`, `funny`), `playtime_min` (query, optional), `playtime_max` (query, optional), `review_language` (query, optional), `cc` (query, optional), `l` (query, optional) | Get the store's community-recommended reviews feed |
| `featured` | `featured` | `steam.featured` | `GET /steam/featured` | `cc` (query, optional), `l` (query, optional) | Get the Steam store featured capsules |
| `featuredCategories` | `featured_categories` | `steam.featured_categories` | `GET /steam/featured-categories` | `cc` (query, optional), `l` (query, optional) | Get Steam top sellers, new releases, specials and coming soon |
| `guide` | `guide` | `steam.guide` | `GET /steam/guides/{id}` | `id` (path, required) | Get a public Steam Community Guide |
| `guideComments` | `guide_comments` | `steam.guide_comments` | `GET /steam/guides/{id}/comments` | `id` (path, required), `owner_id` (query, required), `start` (query, optional), `count` (query, optional) | List public comments on a Steam Community Guide |
| `guides` | `guides` | `steam.guides` | `GET /steam/guides` | `appid` (query, required), `term` (query, optional), `sort` (query, optional; values: `home`, `trend`, `toprated`, `mostrecent`), `language` (query, optional; values: `Bulgarian`, `schinese`, `tchinese`, `Czech`, `Danish`, `Dutch`, `English`, `Finnish`, `French`, `German`, `Greek`, `Hungarian`, `Italian`, `Japanese`, `Korean`, `Norwegian`, `Polish`, `Portuguese`, `brazilian`, `Romanian`, `Russian`, `Spanish`, `Swedish`, `Thai`, `Turkish`, `Ukrainian`, `latam`, `vietnamese`), `locale` (query, optional; values: `schinese`, `tchinese`, `japanese`, `koreana`, `thai`, `indonesian`, `malay`, `bulgarian`, `czech`, `danish`, `german`, `spanish`, `latam`, `greek`, `french`, `italian`, `hungarian`, `dutch`, `norwegian`, `polish`, `portuguese`, `brazilian`, `romanian`, `russian`, `finnish`, `swedish`, `turkish`, `vietnamese`, `ukrainian`), `category` (query, optional; values: `Achievements`, `Characters`, `Classes`, `Co-op`, `Crafting`, `Game Modes`, `Gameplay Basics`, `Loot`, `Maps or Levels`, `Modding or Configuration`, `Multiplayer`, `Secrets`, `Story or Lore`, `Trading`, `Walkthroughs`, `Weapons`, `Workshop`), `tag` (query, optional), `page` (query, optional), `page_size` (query, optional; values: `9`, `18`, `30`) | Browse public Steam Community Guides |
| `guidesAuthor` | `guides_author` | `steam.guides_author` | `GET /steam/guides/authors/{profile}` | `profile` (path, required), `view` (query, optional; values: `items`, `favorited`), `appid` (query, optional), `locale` (query, optional; values: `schinese`, `tchinese`, `japanese`, `koreana`, `thai`, `indonesian`, `malay`, `bulgarian`, `czech`, `danish`, `german`, `spanish`, `latam`, `greek`, `french`, `italian`, `hungarian`, `dutch`, `norwegian`, `polish`, `portuguese`, `brazilian`, `romanian`, `russian`, `finnish`, `swedish`, `turkish`, `vietnamese`, `ukrainian`), `page` (query, optional), `page_size` (query, optional; values: `9`, `18`, `30`) | Browse public guides on a Steam profile |
| `guidesAuthorDiscovery` | `guides_author_discovery` | `steam.guides_author_discovery` | `GET /steam/guides/authors/{profile}/discovery` | `profile` (path, required) | Discover profile Guides views and game filters |
| `guidesDiscovery` | `guides_discovery` | `steam.guides_discovery` | `GET /steam/guides/discovery` | `appid` (query, required) | Discover Steam Community Guides filters |
| `guidesFeatured` | `guides_featured` | `steam.guides_featured` | `GET /steam/guides/featured` | — | List featured Steam Community Guides |
| `items` | `items` | `steam.items` | `GET /steam/items` | `appids` (query, required), `cc` (query, optional), `l` (query, optional), `include` (query, optional) | Resolve a batch of app ids to store items with weighted tags |
| `news` | `news` | `steam.news` | `GET /steam/news` | `appid` (query, required), `count` (query, optional), `maxlength` (query, optional) | Get recent news posts for a Steam app |
| `package` | `package` | `steam.package` | `GET /steam/package` | `packageid` (query, required), `cc` (query, optional), `l` (query, optional) | Get Steam store details for a package |
| `players` | `players` | `steam.players` | `GET /steam/players` | `appid` (query, required) | Get the current concurrent-player count for a Steam app |
| `reviews` | `reviews` | `steam.reviews` | `GET /steam/reviews` | `appid` (query, required), `filter` (query, optional; values: `recent`, `updated`, `all`), `language` (query, optional), `review_type` (query, optional; values: `all`, `positive`, `negative`), `purchase_type` (query, optional; values: `all`, `steam`, `non_steam_purchase`), `day_range` (query, optional), `num_per_page` (query, optional), `cursor` (query, optional) | List reviews for a Steam app |
| `reviewsHistogram` | `reviews_histogram` | `steam.reviews_histogram` | `GET /steam/reviews/histogram` | `appid` (query, required), `language` (query, optional) | Get the review up/down histogram for a Steam app |
| `search` | `search` | `steam.search` | `GET /steam/search` | `term` (query, required), `cc` (query, optional), `l` (query, optional) | Search the Steam store by title |
| `searchResults` | `search_results` | `steam.search_results` | `GET /steam/search/results` | `term` (query, required), `start` (query, optional), `count` (query, optional), `sort_by` (query, optional; values: `Relevance`, `Released_DESC`, `Name_ASC`, `Price_ASC`, `Price_DESC`, `Reviews_DESC`), `cc` (query, optional), `l` (query, optional) | Faceted, paginated Steam store search |
| `steamspy` | `steamspy` | `steam.steamspy` | `GET /steam/steamspy` | `appid` (query, required) | Get SteamSpy third-party ownership and playtime estimates |
| `tags` | `tags` | `steam.tags` | `GET /steam/tags` | `tags` (query, optional), `untags` (query, optional), `category1` (query, optional), `category2` (query, optional), `category3` (query, optional), `os` (query, optional), `maxprice` (query, optional), `specials` (query, optional), `hidef2p` (query, optional), `deck_compatibility` (query, optional; values: `1`, `2`, `3`), `vrsupport` (query, optional), `filter` (query, optional; values: `globaltopsellers`, `topsellers`, `popularnew`, `comingsoon`), `supportedlang` (query, optional), `sort_by` (query, optional; values: `Relevance`, `Released_DESC`, `Name_ASC`, `Price_ASC`, `Price_DESC`, `Reviews_DESC`), `start` (query, optional), `count` (query, optional), `cc` (query, optional), `l` (query, optional) | Browse the Steam store by community tag and store facets |
| `tagsList` | `tags_list` | `steam.tags_list` | `GET /steam/tags/list` | `l` (query, optional) | List Steam community tag ids and names |
| `topSellers` | `top_sellers` | `steam.top_sellers` | `GET /steam/top-sellers` | `cc` (query, optional), `l` (query, optional), `start` (query, optional), `count` (query, optional), `start_date` (query, optional) | Get Steam's weekly top-sellers chart for a country |

## Client forms

- JavaScript: import `SteamClient` (also exported as `Client`) from `@crawlora-org/steam`; use `new SteamClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SteamClient` (also exported as `Client`) from `crawlora_steam`; use `with SteamClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSteamClient`, used with `async with` and `await`.
- Rust: add `crawlora-steam` with Cargo; import `Client` and the generated operation parameter struct, then call `client.steam.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-steam/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
