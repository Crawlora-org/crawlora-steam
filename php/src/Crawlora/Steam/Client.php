<?php

declare(strict_types=1);

namespace Crawlora\Steam;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'steam';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 28;
    public const OPERATION_IDS = ["steam-achievements", "steam-app", "steam-category", "steam-charts-concurrent", "steam-charts-most-played", "steam-charts-top-releases", "steam-community-recommendations", "steam-featured", "steam-featured-categories", "steam-guide", "steam-guide-comments", "steam-guides", "steam-guides-author", "steam-guides-author-discovery", "steam-guides-discovery", "steam-guides-featured", "steam-items", "steam-news", "steam-package", "steam-players", "steam-reviews", "steam-reviews-histogram", "steam-search", "steam-search-results", "steam-steamspy", "steam-tags", "steam-tags-list", "steam-top-sellers"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"steam-achievements": {"bodyParam": null, "bodyRequired": false, "id": "steam-achievements", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "440"}], "path": "/steam/achievements", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-app": {"bodyParam": null, "bodyRequired": false, "id": "steam-app", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}, {"description": "Comma-separated fields: basic, price_overview, developers, publishers, categories, genres, release_date, platforms, metacritic, achievements, screenshots, movies, recommendations, controller_support, dlc, short_description, supported_languages, packages, package_groups, ratings, content_descriptors, background", "in": "query", "name": "filters", "type": "string"}], "path": "/steam/app", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"in": "query", "name": "filters", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-category": {"bodyParam": null, "bodyRequired": false, "id": "steam-category", "method": "GET", "params": [{"description": "Community tag id (numeric) or tag name slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "rogue_like"}, {"default": false, "description": "Only free titles", "in": "query", "name": "free", "type": "boolean"}, {"default": false, "description": "Only already-released titles", "in": "query", "name": "released_only", "type": "boolean"}, {"default": false, "description": "Only unreleased / coming-soon titles", "in": "query", "name": "coming_soon_only", "type": "boolean"}, {"default": 0, "description": "Result offset for pagination", "in": "query", "name": "start", "type": "integer"}, {"default": 25, "description": "Results per page (max 100)", "in": "query", "name": "count", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name", "in": "query", "name": "l", "type": "string"}], "path": "/steam/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "free", "type": "boolean"}, {"in": "query", "name": "released_only", "type": "boolean"}, {"in": "query", "name": "coming_soon_only", "type": "boolean"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-charts-concurrent": {"bodyParam": null, "bodyRequired": false, "id": "steam-charts-concurrent", "method": "GET", "params": [{"default": true, "description": "Attach game name and review summary to each rank", "in": "query", "name": "enrich", "type": "boolean"}, {"default": "us", "description": "Store country code (ISO) for name enrichment", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name for name enrichment", "in": "query", "name": "l", "type": "string"}], "path": "/steam/charts/concurrent", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "enrich", "type": "boolean"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-charts-most-played": {"bodyParam": null, "bodyRequired": false, "id": "steam-charts-most-played", "method": "GET", "params": [{"default": true, "description": "Attach game name and review summary to each rank", "in": "query", "name": "enrich", "type": "boolean"}, {"default": "us", "description": "Store country code (ISO) for name enrichment", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name for name enrichment", "in": "query", "name": "l", "type": "string"}], "path": "/steam/charts/most-played", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "enrich", "type": "boolean"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-charts-top-releases": {"bodyParam": null, "bodyRequired": false, "id": "steam-charts-top-releases", "method": "GET", "params": [], "path": "/steam/charts/top-releases", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "steam-community-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "steam-community-recommendations", "method": "GET", "params": [{"default": "helpful", "description": "Review kind / sort", "enum": ["helpful", "recent", "funny"], "in": "query", "name": "review_filter", "type": "string"}, {"default": 0, "description": "Minimum reviewer playtime in hours (0 = no minimum)", "in": "query", "name": "playtime_min", "type": "integer"}, {"default": 0, "description": "Maximum reviewer playtime in hours (0 = no maximum)", "in": "query", "name": "playtime_max", "type": "integer"}, {"default": "my_languages", "description": "Review language: 'my_languages' or a Steam language name", "in": "query", "name": "review_language", "type": "string"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/community-recommendations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["helpful", "recent", "funny"], "in": "query", "name": "review_filter", "type": "string"}, {"in": "query", "name": "playtime_min", "type": "integer"}, {"in": "query", "name": "playtime_max", "type": "integer"}, {"in": "query", "name": "review_language", "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-featured": {"bodyParam": null, "bodyRequired": false, "id": "steam-featured", "method": "GET", "params": [{"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/featured", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-featured-categories": {"bodyParam": null, "bodyRequired": false, "id": "steam-featured-categories", "method": "GET", "params": [{"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/featured-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-guide": {"bodyParam": null, "bodyRequired": false, "id": "steam-guide", "method": "GET", "params": [{"description": "Numeric Steam published guide id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "3852935363"}], "path": "/steam/guides/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "steam-guide-comments": {"bodyParam": null, "bodyRequired": false, "id": "steam-guide-comments", "method": "GET", "params": [{"description": "Numeric Steam published guide id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "3852935363"}, {"description": "Numeric SteamID of the guide owner", "in": "query", "name": "owner_id", "required": true, "type": "string", "x-example": "76561198725390012"}, {"default": 0, "description": "Comment offset", "in": "query", "name": "start", "type": "integer"}, {"default": 10, "description": "Comments per page (maximum 100)", "in": "query", "name": "count", "type": "integer"}], "path": "/steam/guides/{id}/comments", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "owner_id", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}, "steam-guides": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "440"}, {"description": "Optional search text passed to Steam's searchText filter", "in": "query", "name": "term", "type": "string", "x-example": "\"rocket jumping\""}, {"default": "trend", "description": "Steam browse sort", "enum": ["home", "trend", "toprated", "mostrecent"], "in": "query", "name": "sort", "type": "string"}, {"description": "Steam Guides language value", "enum": ["Bulgarian", "schinese", "tchinese", "Czech", "Danish", "Dutch", "English", "Finnish", "French", "German", "Greek", "Hungarian", "Italian", "Japanese", "Korean", "Norwegian", "Polish", "Portuguese", "brazilian", "Romanian", "Russian", "Spanish", "Swedish", "Thai", "Turkish", "Ukrainian", "latam", "vietnamese"], "in": "query", "name": "language", "type": "string"}, {"description": "Steam Community interface locale; does not filter guide language", "enum": ["schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"], "in": "query", "name": "locale", "type": "string"}, {"collectionFormat": "multi", "description": "Steam Guides category labels; repeat to select multiple", "in": "query", "items": {"enum": ["Achievements", "Characters", "Classes", "Co-op", "Crafting", "Game Modes", "Gameplay Basics", "Loot", "Maps or Levels", "Modding or Configuration", "Multiplayer", "Secrets", "Story or Lore", "Trading", "Walkthroughs", "Weapons", "Workshop"], "type": "string"}, "name": "category", "type": "array"}, {"collectionFormat": "multi", "description": "App-specific guide tags or topics; repeat to select multiple, values discovered from /steam/guides/discovery", "in": "query", "items": {"type": "string"}, "name": "tag", "type": "array"}, {"default": 1, "description": "Upstream page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Steam page-size option; the home sort may ignore it", "enum": [9, 18, 30], "in": "query", "name": "page_size", "type": "integer"}], "path": "/steam/guides", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"in": "query", "name": "term", "type": "string"}, {"enum": ["home", "trend", "toprated", "mostrecent"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["Bulgarian", "schinese", "tchinese", "Czech", "Danish", "Dutch", "English", "Finnish", "French", "German", "Greek", "Hungarian", "Italian", "Japanese", "Korean", "Norwegian", "Polish", "Portuguese", "brazilian", "Romanian", "Russian", "Spanish", "Swedish", "Thai", "Turkish", "Ukrainian", "latam", "vietnamese"], "in": "query", "name": "language", "type": "string"}, {"enum": ["schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"], "in": "query", "name": "locale", "type": "string"}, {"collectionFormat": "multi", "enum": ["Achievements", "Characters", "Classes", "Co-op", "Crafting", "Game Modes", "Gameplay Basics", "Loot", "Maps or Levels", "Modding or Configuration", "Multiplayer", "Secrets", "Story or Lore", "Trading", "Walkthroughs", "Weapons", "Workshop"], "in": "query", "name": "category", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "tag", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["9", "18", "30"], "in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "steam-guides-author": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides-author", "method": "GET", "params": [{"description": "Numeric SteamID or vanity profile name", "in": "path", "name": "profile", "required": true, "type": "string", "x-example": "ISovenok"}, {"default": "items", "description": "Profile guide list", "enum": ["items", "favorited"], "in": "query", "name": "view", "type": "string"}, {"description": "Game app id from /steam/guides/authors/{profile}/discovery; 0 selects all games", "in": "query", "name": "appid", "type": "string", "x-example": "440"}, {"description": "Steam Community interface locale; does not filter guides", "enum": ["schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"], "in": "query", "name": "locale", "type": "string"}, {"default": 1, "description": "Upstream page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Steam page-size choice", "enum": [9, 18, 30], "in": "query", "name": "page_size", "type": "integer"}], "path": "/steam/guides/authors/{profile}", "pathParams": ["profile"], "produces": ["application/json"], "queryParams": [{"enum": ["items", "favorited"], "in": "query", "name": "view", "type": "string"}, {"in": "query", "name": "appid", "type": "string"}, {"enum": ["schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"], "in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["9", "18", "30"], "in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "steam-guides-author-discovery": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides-author-discovery", "method": "GET", "params": [{"description": "Numeric SteamID or vanity profile name", "in": "path", "name": "profile", "required": true, "type": "string", "x-example": "ISovenok"}], "path": "/steam/guides/authors/{profile}/discovery", "pathParams": ["profile"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "steam-guides-discovery": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides-discovery", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "440"}], "path": "/steam/guides/discovery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-guides-featured": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides-featured", "method": "GET", "params": [], "path": "/steam/guides/featured", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "steam-items": {"bodyParam": null, "bodyRequired": false, "id": "steam-items", "method": "GET", "params": [{"description": "Comma-separated numeric app ids (max 100)", "in": "query", "name": "appids", "required": true, "type": "string", "x-example": "570,730,1623730"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name", "in": "query", "name": "l", "type": "string"}, {"description": "Optional comma-separated blocks to add to each item, returned in its extras: assets, screenshots, trailers, ratings, full_description, supported_languages, links, included_items, assets_without_overrides, or all (default none)", "in": "query", "name": "include", "type": "string", "x-example": "screenshots,trailers"}], "path": "/steam/items", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appids", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"in": "query", "name": "include", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-news": {"bodyParam": null, "bodyRequired": false, "id": "steam-news", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}, {"default": 10, "description": "Number of posts (max 50)", "in": "query", "name": "count", "type": "integer"}, {"default": 300, "description": "Max characters of each post body; default 300, set -1 for full content", "in": "query", "name": "maxlength", "type": "integer"}], "path": "/steam/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "maxlength", "type": "integer"}], "security": ["ApiKeyAuth"]}, "steam-package": {"bodyParam": null, "bodyRequired": false, "id": "steam-package", "method": "GET", "params": [{"description": "Numeric Steam package id", "in": "query", "name": "packageid", "required": true, "type": "string", "x-example": "68179"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/package", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "packageid", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-players": {"bodyParam": null, "bodyRequired": false, "id": "steam-players", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}], "path": "/steam/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-reviews": {"bodyParam": null, "bodyRequired": false, "id": "steam-reviews", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}, {"default": "recent", "description": "Sort order", "enum": ["recent", "updated", "all"], "in": "query", "name": "filter", "type": "string"}, {"default": "english", "description": "Steam language name or 'all'", "in": "query", "name": "language", "type": "string"}, {"default": "all", "description": "Review sentiment filter", "enum": ["all", "positive", "negative"], "in": "query", "name": "review_type", "type": "string"}, {"default": "all", "description": "Purchase source filter", "enum": ["all", "steam", "non_steam_purchase"], "in": "query", "name": "purchase_type", "type": "string"}, {"default": 365, "description": "Look-back window in days (filter=all only, max 365)", "in": "query", "name": "day_range", "type": "integer"}, {"default": 20, "description": "Reviews per page (max 100)", "in": "query", "name": "num_per_page", "type": "integer"}, {"default": "*", "description": "Pagination cursor from the previous page", "in": "query", "name": "cursor", "type": "string"}], "path": "/steam/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"enum": ["recent", "updated", "all"], "in": "query", "name": "filter", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"enum": ["all", "positive", "negative"], "in": "query", "name": "review_type", "type": "string"}, {"enum": ["all", "steam", "non_steam_purchase"], "in": "query", "name": "purchase_type", "type": "string"}, {"in": "query", "name": "day_range", "type": "integer"}, {"in": "query", "name": "num_per_page", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-reviews-histogram": {"bodyParam": null, "bodyRequired": false, "id": "steam-reviews-histogram", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}, {"default": "english", "description": "Steam language name or 'all'", "in": "query", "name": "language", "type": "string"}], "path": "/steam/reviews/histogram", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-search": {"bodyParam": null, "bodyRequired": false, "id": "steam-search", "method": "GET", "params": [{"description": "Search term", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "portal"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-search-results": {"bodyParam": null, "bodyRequired": false, "id": "steam-search-results", "method": "GET", "params": [{"description": "Search term", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "roguelike"}, {"default": 0, "description": "Result offset for pagination", "in": "query", "name": "start", "type": "integer"}, {"default": 25, "description": "Results per page (max 100)", "in": "query", "name": "count", "type": "integer"}, {"default": "Relevance", "description": "Sort order", "enum": ["Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"], "in": "query", "name": "sort_by", "type": "string"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/search/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"enum": ["Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-steamspy": {"bodyParam": null, "bodyRequired": false, "id": "steam-steamspy", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}], "path": "/steam/steamspy", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-tags": {"bodyParam": null, "bodyRequired": false, "id": "steam-tags", "method": "GET", "params": [{"description": "Comma-separated numeric community tag ids (all must match); resolve ids via /steam/tags/list", "in": "query", "name": "tags", "type": "string", "x-example": "492,4136"}, {"description": "Comma-separated numeric community tag ids to EXCLUDE", "in": "query", "name": "untags", "type": "string", "x-example": "4136"}, {"description": "Numeric Steam store category id (e.g. 998 games, 21 dlc)", "in": "query", "name": "category1", "type": "string", "x-example": "998"}, {"description": "Additional numeric store category id (feature)", "in": "query", "name": "category2", "type": "string", "x-example": "29"}, {"description": "Additional numeric store category id (feature)", "in": "query", "name": "category3", "type": "string", "x-example": "3"}, {"description": "Comma-separated platform filter subset of: win, mac, linux", "in": "query", "name": "os", "type": "string", "x-example": "win,linux"}, {"description": "Maximum price as whole cents in the cc currency, or the literal 'free'", "in": "query", "name": "maxprice", "type": "string", "x-example": "2000"}, {"default": false, "description": "Only discounted titles", "in": "query", "name": "specials", "type": "boolean"}, {"default": false, "description": "Hide free-to-play titles", "in": "query", "name": "hidef2p", "type": "boolean"}, {"description": "Steam Deck compatibility filter: 1 unsupported, 2 playable, 3 verified", "enum": ["1", "2", "3"], "in": "query", "name": "deck_compatibility", "type": "string"}, {"description": "Comma-separated VR-support filter ids (e.g. 401 seated, 402 standing, 403 roomscale)", "in": "query", "name": "vrsupport", "type": "string", "x-example": "401"}, {"description": "Curated preset applied within the other facets", "enum": ["globaltopsellers", "topsellers", "popularnew", "comingsoon"], "in": "query", "name": "filter", "type": "string"}, {"description": "Only titles supporting this Steam language name", "in": "query", "name": "supportedlang", "type": "string", "x-example": "english"}, {"default": "Relevance", "description": "Sort order", "enum": ["Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"], "in": "query", "name": "sort_by", "type": "string"}, {"default": 0, "description": "Result offset for pagination", "in": "query", "name": "start", "type": "integer"}, {"default": 25, "description": "Results per page (max 100)", "in": "query", "name": "count", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tags", "type": "string"}, {"in": "query", "name": "untags", "type": "string"}, {"in": "query", "name": "category1", "type": "string"}, {"in": "query", "name": "category2", "type": "string"}, {"in": "query", "name": "category3", "type": "string"}, {"in": "query", "name": "os", "type": "string"}, {"in": "query", "name": "maxprice", "type": "string"}, {"in": "query", "name": "specials", "type": "boolean"}, {"in": "query", "name": "hidef2p", "type": "boolean"}, {"enum": ["1", "2", "3"], "in": "query", "name": "deck_compatibility", "type": "string"}, {"in": "query", "name": "vrsupport", "type": "string"}, {"enum": ["globaltopsellers", "topsellers", "popularnew", "comingsoon"], "in": "query", "name": "filter", "type": "string"}, {"in": "query", "name": "supportedlang", "type": "string"}, {"enum": ["Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-tags-list": {"bodyParam": null, "bodyRequired": false, "id": "steam-tags-list", "method": "GET", "params": [{"default": "english", "description": "Steam store language name for the tag labels", "in": "query", "name": "l", "type": "string"}], "path": "/steam/tags/list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-top-sellers": {"bodyParam": null, "bodyRequired": false, "id": "steam-top-sellers", "method": "GET", "params": [{"default": "us", "description": "Country code (ISO) whose weekly sales ranking is returned", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name", "in": "query", "name": "l", "type": "string"}, {"default": 0, "description": "Zero-based rank offset of the page (Steam page_start); the next_page_start value in extras is the following page", "in": "query", "maximum": 10000, "minimum": 0, "name": "start", "type": "integer"}, {"description": "Page size, 1-100 (Steam page_count); omit for Steam's default page of 20 ranks", "in": "query", "maximum": 100, "minimum": 1, "name": "count", "type": "integer"}, {"description": "Unix seconds inside the weekly chart you want; Steam snaps it to that chart week and returns the latest week for a future value", "in": "query", "name": "start_date", "type": "integer", "x-example": 1794268800}], "path": "/steam/top-sellers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "start_date", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-steam-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function achievements(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-achievements", $params, $responseType);
    }
    public function app(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-app", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-category", $params, $responseType);
    }
    public function charts_concurrent(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-charts-concurrent", $params, $responseType);
    }
    public function charts_most_played(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-charts-most-played", $params, $responseType);
    }
    public function charts_top_releases(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-charts-top-releases", $params, $responseType);
    }
    public function community_recommendations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-community-recommendations", $params, $responseType);
    }
    public function featured(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-featured", $params, $responseType);
    }
    public function featured_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-featured-categories", $params, $responseType);
    }
    public function guides(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-guides", $params, $responseType);
    }
    public function guides_author(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-guides-author", $params, $responseType);
    }
    public function guides_author_discovery(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-guides-author-discovery", $params, $responseType);
    }
    public function guides_discovery(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-guides-discovery", $params, $responseType);
    }
    public function guides_featured(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-guides-featured", $params, $responseType);
    }
    public function guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-guide", $params, $responseType);
    }
    public function guide_comments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-guide-comments", $params, $responseType);
    }
    public function items(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-items", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-news", $params, $responseType);
    }
    public function package(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-package", $params, $responseType);
    }
    public function players(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-players", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-reviews", $params, $responseType);
    }
    public function reviews_histogram(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-reviews-histogram", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-search", $params, $responseType);
    }
    public function search_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-search-results", $params, $responseType);
    }
    public function steamspy(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-steamspy", $params, $responseType);
    }
    public function tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-tags", $params, $responseType);
    }
    public function tags_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-tags-list", $params, $responseType);
    }
    public function top_sellers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("steam-top-sellers", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
