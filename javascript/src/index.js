import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SteamClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-steam-js/0.1.0" });
    this["achievements"] = (...args) => this.request("steam-achievements", ...args);
    this["app"] = (...args) => this.request("steam-app", ...args);
    this["category"] = (...args) => this.request("steam-category", ...args);
    this["chartsConcurrent"] = (...args) => this.request("steam-charts-concurrent", ...args);
    this["chartsMostPlayed"] = (...args) => this.request("steam-charts-most-played", ...args);
    this["chartsTopReleases"] = (...args) => this.request("steam-charts-top-releases", ...args);
    this["communityRecommendations"] = (...args) => this.request("steam-community-recommendations", ...args);
    this["featured"] = (...args) => this.request("steam-featured", ...args);
    this["featuredCategories"] = (...args) => this.request("steam-featured-categories", ...args);
    this["guides"] = (...args) => this.request("steam-guides", ...args);
    this["guidesAuthor"] = (...args) => this.request("steam-guides-author", ...args);
    this["guidesAuthorDiscovery"] = (...args) => this.request("steam-guides-author-discovery", ...args);
    this["guidesDiscovery"] = (...args) => this.request("steam-guides-discovery", ...args);
    this["guidesFeatured"] = (...args) => this.request("steam-guides-featured", ...args);
    this["guide"] = (...args) => this.request("steam-guide", ...args);
    this["guideComments"] = (...args) => this.request("steam-guide-comments", ...args);
    this["items"] = (...args) => this.request("steam-items", ...args);
    this["news"] = (...args) => this.request("steam-news", ...args);
    this["package"] = (...args) => this.request("steam-package", ...args);
    this["players"] = (...args) => this.request("steam-players", ...args);
    this["reviews"] = (...args) => this.request("steam-reviews", ...args);
    this["reviewsHistogram"] = (...args) => this.request("steam-reviews-histogram", ...args);
    this["search"] = (...args) => this.request("steam-search", ...args);
    this["searchResults"] = (...args) => this.request("steam-search-results", ...args);
    this["steamspy"] = (...args) => this.request("steam-steamspy", ...args);
    this["tags"] = (...args) => this.request("steam-tags", ...args);
    this["tagsList"] = (...args) => this.request("steam-tags-list", ...args);
    this["topSellers"] = (...args) => this.request("steam-top-sellers", ...args);
  }
}

export { SteamClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SteamClient;
