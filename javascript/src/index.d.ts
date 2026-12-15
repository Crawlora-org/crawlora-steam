import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SteamClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  achievements(params: OperationParamsMap["steam-achievements"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  app(params: OperationParamsMap["steam-app"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["steam-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chartsConcurrent(params?: OperationParamsMap["steam-charts-concurrent"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chartsMostPlayed(params?: OperationParamsMap["steam-charts-most-played"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chartsTopReleases(params?: OperationParamsMap["steam-charts-top-releases"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  communityRecommendations(params?: OperationParamsMap["steam-community-recommendations"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  featured(params?: OperationParamsMap["steam-featured"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  featuredCategories(params?: OperationParamsMap["steam-featured-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guides(params: OperationParamsMap["steam-guides"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesAuthor(params: OperationParamsMap["steam-guides-author"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesAuthorDiscovery(params: OperationParamsMap["steam-guides-author-discovery"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesDiscovery(params: OperationParamsMap["steam-guides-discovery"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesFeatured(params?: OperationParamsMap["steam-guides-featured"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guide(params: OperationParamsMap["steam-guide"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guideComments(params: OperationParamsMap["steam-guide-comments"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  items(params: OperationParamsMap["steam-items"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params: OperationParamsMap["steam-news"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  package(params: OperationParamsMap["steam-package"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  players(params: OperationParamsMap["steam-players"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  reviews(params: OperationParamsMap["steam-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  reviewsHistogram(params: OperationParamsMap["steam-reviews-histogram"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["steam-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchResults(params: OperationParamsMap["steam-search-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  steamspy(params: OperationParamsMap["steam-steamspy"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tags(params?: OperationParamsMap["steam-tags"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tagsList(params?: OperationParamsMap["steam-tags-list"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  topSellers(params?: OperationParamsMap["steam-top-sellers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  achievements(params: OperationParamsMap["steam-achievements"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  app(params: OperationParamsMap["steam-app"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["steam-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chartsConcurrent(params?: OperationParamsMap["steam-charts-concurrent"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chartsMostPlayed(params?: OperationParamsMap["steam-charts-most-played"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chartsTopReleases(params?: OperationParamsMap["steam-charts-top-releases"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  communityRecommendations(params?: OperationParamsMap["steam-community-recommendations"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  featured(params?: OperationParamsMap["steam-featured"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  featuredCategories(params?: OperationParamsMap["steam-featured-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guides(params: OperationParamsMap["steam-guides"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesAuthor(params: OperationParamsMap["steam-guides-author"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesAuthorDiscovery(params: OperationParamsMap["steam-guides-author-discovery"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesDiscovery(params: OperationParamsMap["steam-guides-discovery"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesFeatured(params?: OperationParamsMap["steam-guides-featured"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guide(params: OperationParamsMap["steam-guide"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guideComments(params: OperationParamsMap["steam-guide-comments"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  items(params: OperationParamsMap["steam-items"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params: OperationParamsMap["steam-news"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  package(params: OperationParamsMap["steam-package"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  players(params: OperationParamsMap["steam-players"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  reviews(params: OperationParamsMap["steam-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  reviewsHistogram(params: OperationParamsMap["steam-reviews-histogram"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["steam-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchResults(params: OperationParamsMap["steam-search-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  steamspy(params: OperationParamsMap["steam-steamspy"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tags(params?: OperationParamsMap["steam-tags"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tagsList(params?: OperationParamsMap["steam-tags-list"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  topSellers(params?: OperationParamsMap["steam-top-sellers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  achievements(...args: OperationRequestArgs<"steam-achievements">): Promise<OperationResponseMap["steam-achievements"]>;
  app(...args: OperationRequestArgs<"steam-app">): Promise<OperationResponseMap["steam-app"]>;
  category(...args: OperationRequestArgs<"steam-category">): Promise<OperationResponseMap["steam-category"]>;
  chartsConcurrent(...args: OperationRequestArgs<"steam-charts-concurrent">): Promise<OperationResponseMap["steam-charts-concurrent"]>;
  chartsMostPlayed(...args: OperationRequestArgs<"steam-charts-most-played">): Promise<OperationResponseMap["steam-charts-most-played"]>;
  chartsTopReleases(...args: OperationRequestArgs<"steam-charts-top-releases">): Promise<OperationResponseMap["steam-charts-top-releases"]>;
  communityRecommendations(...args: OperationRequestArgs<"steam-community-recommendations">): Promise<OperationResponseMap["steam-community-recommendations"]>;
  featured(...args: OperationRequestArgs<"steam-featured">): Promise<OperationResponseMap["steam-featured"]>;
  featuredCategories(...args: OperationRequestArgs<"steam-featured-categories">): Promise<OperationResponseMap["steam-featured-categories"]>;
  guides(...args: OperationRequestArgs<"steam-guides">): Promise<OperationResponseMap["steam-guides"]>;
  guidesAuthor(...args: OperationRequestArgs<"steam-guides-author">): Promise<OperationResponseMap["steam-guides-author"]>;
  guidesAuthorDiscovery(...args: OperationRequestArgs<"steam-guides-author-discovery">): Promise<OperationResponseMap["steam-guides-author-discovery"]>;
  guidesDiscovery(...args: OperationRequestArgs<"steam-guides-discovery">): Promise<OperationResponseMap["steam-guides-discovery"]>;
  guidesFeatured(...args: OperationRequestArgs<"steam-guides-featured">): Promise<OperationResponseMap["steam-guides-featured"]>;
  guide(...args: OperationRequestArgs<"steam-guide">): Promise<OperationResponseMap["steam-guide"]>;
  guideComments(...args: OperationRequestArgs<"steam-guide-comments">): Promise<OperationResponseMap["steam-guide-comments"]>;
  items(...args: OperationRequestArgs<"steam-items">): Promise<OperationResponseMap["steam-items"]>;
  news(...args: OperationRequestArgs<"steam-news">): Promise<OperationResponseMap["steam-news"]>;
  package(...args: OperationRequestArgs<"steam-package">): Promise<OperationResponseMap["steam-package"]>;
  players(...args: OperationRequestArgs<"steam-players">): Promise<OperationResponseMap["steam-players"]>;
  reviews(...args: OperationRequestArgs<"steam-reviews">): Promise<OperationResponseMap["steam-reviews"]>;
  reviewsHistogram(...args: OperationRequestArgs<"steam-reviews-histogram">): Promise<OperationResponseMap["steam-reviews-histogram"]>;
  search(...args: OperationRequestArgs<"steam-search">): Promise<OperationResponseMap["steam-search"]>;
  searchResults(...args: OperationRequestArgs<"steam-search-results">): Promise<OperationResponseMap["steam-search-results"]>;
  steamspy(...args: OperationRequestArgs<"steam-steamspy">): Promise<OperationResponseMap["steam-steamspy"]>;
  tags(...args: OperationRequestArgs<"steam-tags">): Promise<OperationResponseMap["steam-tags"]>;
  tagsList(...args: OperationRequestArgs<"steam-tags-list">): Promise<OperationResponseMap["steam-tags-list"]>;
  topSellers(...args: OperationRequestArgs<"steam-top-sellers">): Promise<OperationResponseMap["steam-top-sellers"]>;
}
export { SteamClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SteamClient;
