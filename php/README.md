# Crawlora Steam API client for PHP (`crawlora/steam`)

This PHP package calls Crawlora's hosted Steam API at `https://api.crawlora.net/api/v1`. It exposes 28 endpoints covering store catalogue, app details, reviews, charts, community guides, and achievements. It does not call or scrape Steam directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-php-pricing)

## Install

```sh
composer require crawlora/steam
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Steam\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("steam-search", ['term' => 'Counter-Strike 2']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 28 API operations.

## Supported Steam API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-steam/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-steam). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-steam/blob/main/docs/usage.md).
