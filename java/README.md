# Crawlora Steam API client for Java

The official Java client for Crawlora's hosted Steam API. It exposes 28 endpoints covering store catalogue, app details, reviews, charts, community guides, and achievements. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-steam</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-java-console) to get an API key.

```java
import net.crawlora.steam.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("term", "Counter-Strike 2")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Steam API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-steam/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-steam)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-java-api-docs)
