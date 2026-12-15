require "json"
require "net/http"
require "uri"

module Crawlora
  module Steam
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"steam-achievements": {"bodyParam": null, "bodyRequired": false, "id": "steam-achievements", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "440"}], "path": "/steam/achievements", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-app": {"bodyParam": null, "bodyRequired": false, "id": "steam-app", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}, {"description": "Comma-separated fields: basic, price_overview, developers, publishers, categories, genres, release_date, platforms, metacritic, achievements, screenshots, movies, recommendations, controller_support, dlc, short_description, supported_languages, packages, package_groups, ratings, content_descriptors, background", "in": "query", "name": "filters", "type": "string"}], "path": "/steam/app", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"in": "query", "name": "filters", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-category": {"bodyParam": null, "bodyRequired": false, "id": "steam-category", "method": "GET", "params": [{"description": "Community tag id (numeric) or tag name slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "rogue_like"}, {"default": false, "description": "Only free titles", "in": "query", "name": "free", "type": "boolean"}, {"default": false, "description": "Only already-released titles", "in": "query", "name": "released_only", "type": "boolean"}, {"default": false, "description": "Only unreleased / coming-soon titles", "in": "query", "name": "coming_soon_only", "type": "boolean"}, {"default": 0, "description": "Result offset for pagination", "in": "query", "name": "start", "type": "integer"}, {"default": 25, "description": "Results per page (max 100)", "in": "query", "name": "count", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name", "in": "query", "name": "l", "type": "string"}], "path": "/steam/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "free", "type": "boolean"}, {"in": "query", "name": "released_only", "type": "boolean"}, {"in": "query", "name": "coming_soon_only", "type": "boolean"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-charts-concurrent": {"bodyParam": null, "bodyRequired": false, "id": "steam-charts-concurrent", "method": "GET", "params": [{"default": true, "description": "Attach game name and review summary to each rank", "in": "query", "name": "enrich", "type": "boolean"}, {"default": "us", "description": "Store country code (ISO) for name enrichment", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name for name enrichment", "in": "query", "name": "l", "type": "string"}], "path": "/steam/charts/concurrent", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "enrich", "type": "boolean"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-charts-most-played": {"bodyParam": null, "bodyRequired": false, "id": "steam-charts-most-played", "method": "GET", "params": [{"default": true, "description": "Attach game name and review summary to each rank", "in": "query", "name": "enrich", "type": "boolean"}, {"default": "us", "description": "Store country code (ISO) for name enrichment", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name for name enrichment", "in": "query", "name": "l", "type": "string"}], "path": "/steam/charts/most-played", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "enrich", "type": "boolean"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-charts-top-releases": {"bodyParam": null, "bodyRequired": false, "id": "steam-charts-top-releases", "method": "GET", "params": [], "path": "/steam/charts/top-releases", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "steam-community-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "steam-community-recommendations", "method": "GET", "params": [{"default": "helpful", "description": "Review kind / sort", "enum": ["helpful", "recent", "funny"], "in": "query", "name": "review_filter", "type": "string"}, {"default": 0, "description": "Minimum reviewer playtime in hours (0 = no minimum)", "in": "query", "name": "playtime_min", "type": "integer"}, {"default": 0, "description": "Maximum reviewer playtime in hours (0 = no maximum)", "in": "query", "name": "playtime_max", "type": "integer"}, {"default": "my_languages", "description": "Review language: 'my_languages' or a Steam language name", "in": "query", "name": "review_language", "type": "string"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/community-recommendations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["helpful", "recent", "funny"], "in": "query", "name": "review_filter", "type": "string"}, {"in": "query", "name": "playtime_min", "type": "integer"}, {"in": "query", "name": "playtime_max", "type": "integer"}, {"in": "query", "name": "review_language", "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-featured": {"bodyParam": null, "bodyRequired": false, "id": "steam-featured", "method": "GET", "params": [{"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/featured", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-featured-categories": {"bodyParam": null, "bodyRequired": false, "id": "steam-featured-categories", "method": "GET", "params": [{"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/featured-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-guide": {"bodyParam": null, "bodyRequired": false, "id": "steam-guide", "method": "GET", "params": [{"description": "Numeric Steam published guide id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "3852935363"}], "path": "/steam/guides/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "steam-guide-comments": {"bodyParam": null, "bodyRequired": false, "id": "steam-guide-comments", "method": "GET", "params": [{"description": "Numeric Steam published guide id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "3852935363"}, {"description": "Numeric SteamID of the guide owner", "in": "query", "name": "owner_id", "required": true, "type": "string", "x-example": "76561198725390012"}, {"default": 0, "description": "Comment offset", "in": "query", "name": "start", "type": "integer"}, {"default": 10, "description": "Comments per page (maximum 100)", "in": "query", "name": "count", "type": "integer"}], "path": "/steam/guides/{id}/comments", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "owner_id", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}, "steam-guides": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "440"}, {"description": "Optional search text passed to Steam's searchText filter", "in": "query", "name": "term", "type": "string", "x-example": "\"rocket jumping\""}, {"default": "trend", "description": "Steam browse sort", "enum": ["home", "trend", "toprated", "mostrecent"], "in": "query", "name": "sort", "type": "string"}, {"description": "Steam Guides language value", "enum": ["Bulgarian", "schinese", "tchinese", "Czech", "Danish", "Dutch", "English", "Finnish", "French", "German", "Greek", "Hungarian", "Italian", "Japanese", "Korean", "Norwegian", "Polish", "Portuguese", "brazilian", "Romanian", "Russian", "Spanish", "Swedish", "Thai", "Turkish", "Ukrainian", "latam", "vietnamese"], "in": "query", "name": "language", "type": "string"}, {"description": "Steam Community interface locale; does not filter guide language", "enum": ["schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"], "in": "query", "name": "locale", "type": "string"}, {"collectionFormat": "multi", "description": "Steam Guides category labels; repeat to select multiple", "in": "query", "items": {"enum": ["Achievements", "Characters", "Classes", "Co-op", "Crafting", "Game Modes", "Gameplay Basics", "Loot", "Maps or Levels", "Modding or Configuration", "Multiplayer", "Secrets", "Story or Lore", "Trading", "Walkthroughs", "Weapons", "Workshop"], "type": "string"}, "name": "category", "type": "array"}, {"collectionFormat": "multi", "description": "App-specific guide tags or topics; repeat to select multiple, values discovered from /steam/guides/discovery", "in": "query", "items": {"type": "string"}, "name": "tag", "type": "array"}, {"default": 1, "description": "Upstream page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Steam page-size option; the home sort may ignore it", "enum": [9, 18, 30], "in": "query", "name": "page_size", "type": "integer"}], "path": "/steam/guides", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"in": "query", "name": "term", "type": "string"}, {"enum": ["home", "trend", "toprated", "mostrecent"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["Bulgarian", "schinese", "tchinese", "Czech", "Danish", "Dutch", "English", "Finnish", "French", "German", "Greek", "Hungarian", "Italian", "Japanese", "Korean", "Norwegian", "Polish", "Portuguese", "brazilian", "Romanian", "Russian", "Spanish", "Swedish", "Thai", "Turkish", "Ukrainian", "latam", "vietnamese"], "in": "query", "name": "language", "type": "string"}, {"enum": ["schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"], "in": "query", "name": "locale", "type": "string"}, {"collectionFormat": "multi", "enum": ["Achievements", "Characters", "Classes", "Co-op", "Crafting", "Game Modes", "Gameplay Basics", "Loot", "Maps or Levels", "Modding or Configuration", "Multiplayer", "Secrets", "Story or Lore", "Trading", "Walkthroughs", "Weapons", "Workshop"], "in": "query", "name": "category", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "tag", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["9", "18", "30"], "in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "steam-guides-author": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides-author", "method": "GET", "params": [{"description": "Numeric SteamID or vanity profile name", "in": "path", "name": "profile", "required": true, "type": "string", "x-example": "ISovenok"}, {"default": "items", "description": "Profile guide list", "enum": ["items", "favorited"], "in": "query", "name": "view", "type": "string"}, {"description": "Game app id from /steam/guides/authors/{profile}/discovery; 0 selects all games", "in": "query", "name": "appid", "type": "string", "x-example": "440"}, {"description": "Steam Community interface locale; does not filter guides", "enum": ["schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"], "in": "query", "name": "locale", "type": "string"}, {"default": 1, "description": "Upstream page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Steam page-size choice", "enum": [9, 18, 30], "in": "query", "name": "page_size", "type": "integer"}], "path": "/steam/guides/authors/{profile}", "pathParams": ["profile"], "produces": ["application/json"], "queryParams": [{"enum": ["items", "favorited"], "in": "query", "name": "view", "type": "string"}, {"in": "query", "name": "appid", "type": "string"}, {"enum": ["schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"], "in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["9", "18", "30"], "in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "steam-guides-author-discovery": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides-author-discovery", "method": "GET", "params": [{"description": "Numeric SteamID or vanity profile name", "in": "path", "name": "profile", "required": true, "type": "string", "x-example": "ISovenok"}], "path": "/steam/guides/authors/{profile}/discovery", "pathParams": ["profile"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "steam-guides-discovery": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides-discovery", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "440"}], "path": "/steam/guides/discovery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-guides-featured": {"bodyParam": null, "bodyRequired": false, "id": "steam-guides-featured", "method": "GET", "params": [], "path": "/steam/guides/featured", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "steam-items": {"bodyParam": null, "bodyRequired": false, "id": "steam-items", "method": "GET", "params": [{"description": "Comma-separated numeric app ids (max 100)", "in": "query", "name": "appids", "required": true, "type": "string", "x-example": "570,730,1623730"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name", "in": "query", "name": "l", "type": "string"}, {"description": "Optional comma-separated blocks to add to each item, returned in its extras: assets, screenshots, trailers, ratings, full_description, supported_languages, links, included_items, assets_without_overrides, or all (default none)", "in": "query", "name": "include", "type": "string", "x-example": "screenshots,trailers"}], "path": "/steam/items", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appids", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"in": "query", "name": "include", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-news": {"bodyParam": null, "bodyRequired": false, "id": "steam-news", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}, {"default": 10, "description": "Number of posts (max 50)", "in": "query", "name": "count", "type": "integer"}, {"default": 300, "description": "Max characters of each post body; default 300, set -1 for full content", "in": "query", "name": "maxlength", "type": "integer"}], "path": "/steam/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "maxlength", "type": "integer"}], "security": ["ApiKeyAuth"]}, "steam-package": {"bodyParam": null, "bodyRequired": false, "id": "steam-package", "method": "GET", "params": [{"description": "Numeric Steam package id", "in": "query", "name": "packageid", "required": true, "type": "string", "x-example": "68179"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/package", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "packageid", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-players": {"bodyParam": null, "bodyRequired": false, "id": "steam-players", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}], "path": "/steam/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-reviews": {"bodyParam": null, "bodyRequired": false, "id": "steam-reviews", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}, {"default": "recent", "description": "Sort order", "enum": ["recent", "updated", "all"], "in": "query", "name": "filter", "type": "string"}, {"default": "english", "description": "Steam language name or 'all'", "in": "query", "name": "language", "type": "string"}, {"default": "all", "description": "Review sentiment filter", "enum": ["all", "positive", "negative"], "in": "query", "name": "review_type", "type": "string"}, {"default": "all", "description": "Purchase source filter", "enum": ["all", "steam", "non_steam_purchase"], "in": "query", "name": "purchase_type", "type": "string"}, {"default": 365, "description": "Look-back window in days (filter=all only, max 365)", "in": "query", "name": "day_range", "type": "integer"}, {"default": 20, "description": "Reviews per page (max 100)", "in": "query", "name": "num_per_page", "type": "integer"}, {"default": "*", "description": "Pagination cursor from the previous page", "in": "query", "name": "cursor", "type": "string"}], "path": "/steam/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"enum": ["recent", "updated", "all"], "in": "query", "name": "filter", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"enum": ["all", "positive", "negative"], "in": "query", "name": "review_type", "type": "string"}, {"enum": ["all", "steam", "non_steam_purchase"], "in": "query", "name": "purchase_type", "type": "string"}, {"in": "query", "name": "day_range", "type": "integer"}, {"in": "query", "name": "num_per_page", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-reviews-histogram": {"bodyParam": null, "bodyRequired": false, "id": "steam-reviews-histogram", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}, {"default": "english", "description": "Steam language name or 'all'", "in": "query", "name": "language", "type": "string"}], "path": "/steam/reviews/histogram", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}, {"in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-search": {"bodyParam": null, "bodyRequired": false, "id": "steam-search", "method": "GET", "params": [{"description": "Search term", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "portal"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-search-results": {"bodyParam": null, "bodyRequired": false, "id": "steam-search-results", "method": "GET", "params": [{"description": "Search term", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "roguelike"}, {"default": 0, "description": "Result offset for pagination", "in": "query", "name": "start", "type": "integer"}, {"default": 25, "description": "Results per page (max 100)", "in": "query", "name": "count", "type": "integer"}, {"default": "Relevance", "description": "Sort order", "enum": ["Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"], "in": "query", "name": "sort_by", "type": "string"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/search/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"enum": ["Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-steamspy": {"bodyParam": null, "bodyRequired": false, "id": "steam-steamspy", "method": "GET", "params": [{"description": "Numeric Steam app id", "in": "query", "name": "appid", "required": true, "type": "string", "x-example": "570"}], "path": "/steam/steamspy", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "appid", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-tags": {"bodyParam": null, "bodyRequired": false, "id": "steam-tags", "method": "GET", "params": [{"description": "Comma-separated numeric community tag ids (all must match); resolve ids via /steam/tags/list", "in": "query", "name": "tags", "type": "string", "x-example": "492,4136"}, {"description": "Comma-separated numeric community tag ids to EXCLUDE", "in": "query", "name": "untags", "type": "string", "x-example": "4136"}, {"description": "Numeric Steam store category id (e.g. 998 games, 21 dlc)", "in": "query", "name": "category1", "type": "string", "x-example": "998"}, {"description": "Additional numeric store category id (feature)", "in": "query", "name": "category2", "type": "string", "x-example": "29"}, {"description": "Additional numeric store category id (feature)", "in": "query", "name": "category3", "type": "string", "x-example": "3"}, {"description": "Comma-separated platform filter subset of: win, mac, linux", "in": "query", "name": "os", "type": "string", "x-example": "win,linux"}, {"description": "Maximum price as whole cents in the cc currency, or the literal 'free'", "in": "query", "name": "maxprice", "type": "string", "x-example": "2000"}, {"default": false, "description": "Only discounted titles", "in": "query", "name": "specials", "type": "boolean"}, {"default": false, "description": "Hide free-to-play titles", "in": "query", "name": "hidef2p", "type": "boolean"}, {"description": "Steam Deck compatibility filter: 1 unsupported, 2 playable, 3 verified", "enum": ["1", "2", "3"], "in": "query", "name": "deck_compatibility", "type": "string"}, {"description": "Comma-separated VR-support filter ids (e.g. 401 seated, 402 standing, 403 roomscale)", "in": "query", "name": "vrsupport", "type": "string", "x-example": "401"}, {"description": "Curated preset applied within the other facets", "enum": ["globaltopsellers", "topsellers", "popularnew", "comingsoon"], "in": "query", "name": "filter", "type": "string"}, {"description": "Only titles supporting this Steam language name", "in": "query", "name": "supportedlang", "type": "string", "x-example": "english"}, {"default": "Relevance", "description": "Sort order", "enum": ["Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"], "in": "query", "name": "sort_by", "type": "string"}, {"default": 0, "description": "Result offset for pagination", "in": "query", "name": "start", "type": "integer"}, {"default": 25, "description": "Results per page (max 100)", "in": "query", "name": "count", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/steam/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tags", "type": "string"}, {"in": "query", "name": "untags", "type": "string"}, {"in": "query", "name": "category1", "type": "string"}, {"in": "query", "name": "category2", "type": "string"}, {"in": "query", "name": "category3", "type": "string"}, {"in": "query", "name": "os", "type": "string"}, {"in": "query", "name": "maxprice", "type": "string"}, {"in": "query", "name": "specials", "type": "boolean"}, {"in": "query", "name": "hidef2p", "type": "boolean"}, {"enum": ["1", "2", "3"], "in": "query", "name": "deck_compatibility", "type": "string"}, {"in": "query", "name": "vrsupport", "type": "string"}, {"enum": ["globaltopsellers", "topsellers", "popularnew", "comingsoon"], "in": "query", "name": "filter", "type": "string"}, {"in": "query", "name": "supportedlang", "type": "string"}, {"enum": ["Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-tags-list": {"bodyParam": null, "bodyRequired": false, "id": "steam-tags-list", "method": "GET", "params": [{"default": "english", "description": "Steam store language name for the tag labels", "in": "query", "name": "l", "type": "string"}], "path": "/steam/tags/list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "steam-top-sellers": {"bodyParam": null, "bodyRequired": false, "id": "steam-top-sellers", "method": "GET", "params": [{"default": "us", "description": "Country code (ISO) whose weekly sales ranking is returned", "in": "query", "name": "cc", "type": "string"}, {"default": "english", "description": "Steam store language name", "in": "query", "name": "l", "type": "string"}, {"default": 0, "description": "Zero-based rank offset of the page (Steam page_start); the next_page_start value in extras is the following page", "in": "query", "maximum": 10000, "minimum": 0, "name": "start", "type": "integer"}, {"description": "Page size, 1-100 (Steam page_count); omit for Steam's default page of 20 ranks", "in": "query", "maximum": 100, "minimum": 1, "name": "count", "type": "integer"}, {"description": "Unix seconds inside the weekly chart you want; Steam snaps it to that chart week and returns the latest week for a future value", "in": "query", "name": "start_date", "type": "integer", "x-example": 1794268800}], "path": "/steam/top-sellers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "start_date", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["steam-achievements", "steam-app", "steam-category", "steam-charts-concurrent", "steam-charts-most-played", "steam-charts-top-releases", "steam-community-recommendations", "steam-featured", "steam-featured-categories", "steam-guide", "steam-guide-comments", "steam-guides", "steam-guides-author", "steam-guides-author-discovery", "steam-guides-discovery", "steam-guides-featured", "steam-items", "steam-news", "steam-package", "steam-players", "steam-reviews", "steam-reviews-histogram", "steam-search", "steam-search-results", "steam-steamspy", "steam-tags", "steam-tags-list", "steam-top-sellers"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-steam-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('achievements') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-achievements', params, response_type: response_type)
      end
      define_method('app') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-app', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-category', params, response_type: response_type)
      end
      define_method('charts_concurrent') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-charts-concurrent', params, response_type: response_type)
      end
      define_method('charts_most_played') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-charts-most-played', params, response_type: response_type)
      end
      define_method('charts_top_releases') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-charts-top-releases', params, response_type: response_type)
      end
      define_method('community_recommendations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-community-recommendations', params, response_type: response_type)
      end
      define_method('featured') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-featured', params, response_type: response_type)
      end
      define_method('featured_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-featured-categories', params, response_type: response_type)
      end
      define_method('guides') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-guides', params, response_type: response_type)
      end
      define_method('guides_author') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-guides-author', params, response_type: response_type)
      end
      define_method('guides_author_discovery') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-guides-author-discovery', params, response_type: response_type)
      end
      define_method('guides_discovery') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-guides-discovery', params, response_type: response_type)
      end
      define_method('guides_featured') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-guides-featured', params, response_type: response_type)
      end
      define_method('guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-guide', params, response_type: response_type)
      end
      define_method('guide_comments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-guide-comments', params, response_type: response_type)
      end
      define_method('items') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-items', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-news', params, response_type: response_type)
      end
      define_method('package') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-package', params, response_type: response_type)
      end
      define_method('players') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-players', params, response_type: response_type)
      end
      define_method('reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-reviews', params, response_type: response_type)
      end
      define_method('reviews_histogram') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-reviews-histogram', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-search', params, response_type: response_type)
      end
      define_method('search_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-search-results', params, response_type: response_type)
      end
      define_method('steamspy') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-steamspy', params, response_type: response_type)
      end
      define_method('tags') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-tags', params, response_type: response_type)
      end
      define_method('tags_list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-tags-list', params, response_type: response_type)
      end
      define_method('top_sellers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('steam-top-sellers', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
