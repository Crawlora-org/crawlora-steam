# @crawlora-org/steam — Steam API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Steam API.
It exposes 28 API endpoints for store catalogue, app details, reviews, charts, community guides, and achievements through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-javascript-homepage). It does not run a browser or scrape Steam locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Steam or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-javascript-pricing)

## Install

```sh
npm install @crawlora-org/steam
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SteamClient } from "@crawlora-org/steam";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SteamClient({ apiKey });
const result1 = await client.search({ term: "Counter-Strike 2" });
console.log(result1);
const result2 = await client.guides({ appid: "730" });
console.log(result2);
```

The client also exports `Client` as an alias for `SteamClient`. Operation
methods are available directly in camelCase and through the `steam`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-steam/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-steam/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Steam API endpoints

This package exposes each route below as a direct method and through the `steam` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-steam/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
