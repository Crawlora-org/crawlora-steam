package net.crawlora.steam;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Steam endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 28;
    public static final List<String> OPERATION_IDS = List.of(
            "steam-achievements",
            "steam-app",
            "steam-category",
            "steam-charts-concurrent",
            "steam-charts-most-played",
            "steam-charts-top-releases",
            "steam-community-recommendations",
            "steam-featured",
            "steam-featured-categories",
            "steam-guide",
            "steam-guide-comments",
            "steam-guides",
            "steam-guides-author",
            "steam-guides-author-discovery",
            "steam-guides-discovery",
            "steam-guides-featured",
            "steam-items",
            "steam-news",
            "steam-package",
            "steam-players",
            "steam-reviews",
            "steam-reviews-histogram",
            "steam-search",
            "steam-search-results",
            "steam-steamspy",
            "steam-tags",
            "steam-tags-list",
            "steam-top-sellers"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("steam-achievements", new Operation("steam-achievements", "GET", "/steam/achievements", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-app", new Operation("steam-app", "GET", "/steam/app", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv")), Map.entry("filters", new Param("filters", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-category", new Operation("steam-category", "GET", "/steam/category/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("free", new Param("free", "query", false, "boolean", List.of(), "csv")), Map.entry("released_only", new Param("released_only", "query", false, "boolean", List.of(), "csv")), Map.entry("coming_soon_only", new Param("coming_soon_only", "query", false, "boolean", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-charts-concurrent", new Operation("steam-charts-concurrent", "GET", "/steam/charts/concurrent", Map.ofEntries(Map.entry("enrich", new Param("enrich", "query", false, "boolean", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-charts-most-played", new Operation("steam-charts-most-played", "GET", "/steam/charts/most-played", Map.ofEntries(Map.entry("enrich", new Param("enrich", "query", false, "boolean", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-charts-top-releases", new Operation("steam-charts-top-releases", "GET", "/steam/charts/top-releases", Map.of(), List.of("application/json")));
        operations.put("steam-community-recommendations", new Operation("steam-community-recommendations", "GET", "/steam/community-recommendations", Map.ofEntries(Map.entry("review_filter", new Param("review_filter", "query", false, "string", List.of("helpful", "recent", "funny"), "csv")), Map.entry("playtime_min", new Param("playtime_min", "query", false, "integer", List.of(), "csv")), Map.entry("playtime_max", new Param("playtime_max", "query", false, "integer", List.of(), "csv")), Map.entry("review_language", new Param("review_language", "query", false, "string", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-featured", new Operation("steam-featured", "GET", "/steam/featured", Map.ofEntries(Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-featured-categories", new Operation("steam-featured-categories", "GET", "/steam/featured-categories", Map.ofEntries(Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-guides", new Operation("steam-guides", "GET", "/steam/guides", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv")), Map.entry("term", new Param("term", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("home", "trend", "toprated", "mostrecent"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("Bulgarian", "schinese", "tchinese", "Czech", "Danish", "Dutch", "English", "Finnish", "French", "German", "Greek", "Hungarian", "Italian", "Japanese", "Korean", "Norwegian", "Polish", "Portuguese", "brazilian", "Romanian", "Russian", "Spanish", "Swedish", "Thai", "Turkish", "Ukrainian", "latam", "vietnamese"), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"), "csv")), Map.entry("category", new Param("category", "query", false, "array", List.of("Achievements", "Characters", "Classes", "Co-op", "Crafting", "Game Modes", "Gameplay Basics", "Loot", "Maps or Levels", "Modding or Configuration", "Multiplayer", "Secrets", "Story or Lore", "Trading", "Walkthroughs", "Weapons", "Workshop"), "multi")), Map.entry("tag", new Param("tag", "query", false, "array", List.of(), "multi")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of("9", "18", "30"), "csv"))), List.of("application/json")));
        operations.put("steam-guides-author", new Operation("steam-guides-author", "GET", "/steam/guides/authors/{profile}", Map.ofEntries(Map.entry("profile", new Param("profile", "path", true, "string", List.of(), "csv")), Map.entry("view", new Param("view", "query", false, "string", List.of("items", "favorited"), "csv")), Map.entry("appid", new Param("appid", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("schinese", "tchinese", "japanese", "koreana", "thai", "indonesian", "malay", "bulgarian", "czech", "danish", "german", "spanish", "latam", "greek", "french", "italian", "hungarian", "dutch", "norwegian", "polish", "portuguese", "brazilian", "romanian", "russian", "finnish", "swedish", "turkish", "vietnamese", "ukrainian"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of("9", "18", "30"), "csv"))), List.of("application/json")));
        operations.put("steam-guides-author-discovery", new Operation("steam-guides-author-discovery", "GET", "/steam/guides/authors/{profile}/discovery", Map.ofEntries(Map.entry("profile", new Param("profile", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-guides-discovery", new Operation("steam-guides-discovery", "GET", "/steam/guides/discovery", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-guides-featured", new Operation("steam-guides-featured", "GET", "/steam/guides/featured", Map.of(), List.of("application/json")));
        operations.put("steam-guide", new Operation("steam-guide", "GET", "/steam/guides/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-guide-comments", new Operation("steam-guide-comments", "GET", "/steam/guides/{id}/comments", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv")), Map.entry("owner_id", new Param("owner_id", "query", true, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-items", new Operation("steam-items", "GET", "/steam/items", Map.ofEntries(Map.entry("appids", new Param("appids", "query", true, "string", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv")), Map.entry("include", new Param("include", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-news", new Operation("steam-news", "GET", "/steam/news", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("maxlength", new Param("maxlength", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-package", new Operation("steam-package", "GET", "/steam/package", Map.ofEntries(Map.entry("packageid", new Param("packageid", "query", true, "string", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-players", new Operation("steam-players", "GET", "/steam/players", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-reviews", new Operation("steam-reviews", "GET", "/steam/reviews", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "string", List.of("recent", "updated", "all"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("review_type", new Param("review_type", "query", false, "string", List.of("all", "positive", "negative"), "csv")), Map.entry("purchase_type", new Param("purchase_type", "query", false, "string", List.of("all", "steam", "non_steam_purchase"), "csv")), Map.entry("day_range", new Param("day_range", "query", false, "integer", List.of(), "csv")), Map.entry("num_per_page", new Param("num_per_page", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-reviews-histogram", new Operation("steam-reviews-histogram", "GET", "/steam/reviews/histogram", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-search", new Operation("steam-search", "GET", "/steam/search", Map.ofEntries(Map.entry("term", new Param("term", "query", true, "string", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-search-results", new Operation("steam-search-results", "GET", "/steam/search/results", Map.ofEntries(Map.entry("term", new Param("term", "query", true, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-steamspy", new Operation("steam-steamspy", "GET", "/steam/steamspy", Map.ofEntries(Map.entry("appid", new Param("appid", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-tags", new Operation("steam-tags", "GET", "/steam/tags", Map.ofEntries(Map.entry("tags", new Param("tags", "query", false, "string", List.of(), "csv")), Map.entry("untags", new Param("untags", "query", false, "string", List.of(), "csv")), Map.entry("category1", new Param("category1", "query", false, "string", List.of(), "csv")), Map.entry("category2", new Param("category2", "query", false, "string", List.of(), "csv")), Map.entry("category3", new Param("category3", "query", false, "string", List.of(), "csv")), Map.entry("os", new Param("os", "query", false, "string", List.of(), "csv")), Map.entry("maxprice", new Param("maxprice", "query", false, "string", List.of(), "csv")), Map.entry("specials", new Param("specials", "query", false, "boolean", List.of(), "csv")), Map.entry("hidef2p", new Param("hidef2p", "query", false, "boolean", List.of(), "csv")), Map.entry("deck_compatibility", new Param("deck_compatibility", "query", false, "string", List.of("1", "2", "3"), "csv")), Map.entry("vrsupport", new Param("vrsupport", "query", false, "string", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "string", List.of("globaltopsellers", "topsellers", "popularnew", "comingsoon"), "csv")), Map.entry("supportedlang", new Param("supportedlang", "query", false, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("Relevance", "Released_DESC", "Name_ASC", "Price_ASC", "Price_DESC", "Reviews_DESC"), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-tags-list", new Operation("steam-tags-list", "GET", "/steam/tags/list", Map.ofEntries(Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("steam-top-sellers", new Operation("steam-top-sellers", "GET", "/steam/top-sellers", Map.ofEntries(Map.entry("cc", new Param("cc", "query", false, "string", List.of(), "csv")), Map.entry("l", new Param("l", "query", false, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("start_date", new Param("start_date", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Steam operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object achievements(Map<String, ?> params) { return request("steam-achievements", params); }
    public Object app(Map<String, ?> params) { return request("steam-app", params); }
    public Object category(Map<String, ?> params) { return request("steam-category", params); }
    public Object chartsConcurrent(Map<String, ?> params) { return request("steam-charts-concurrent", params); }
    public Object chartsMostPlayed(Map<String, ?> params) { return request("steam-charts-most-played", params); }
    public Object chartsTopReleases(Map<String, ?> params) { return request("steam-charts-top-releases", params); }
    public Object communityRecommendations(Map<String, ?> params) { return request("steam-community-recommendations", params); }
    public Object featured(Map<String, ?> params) { return request("steam-featured", params); }
    public Object featuredCategories(Map<String, ?> params) { return request("steam-featured-categories", params); }
    public Object guides(Map<String, ?> params) { return request("steam-guides", params); }
    public Object guidesAuthor(Map<String, ?> params) { return request("steam-guides-author", params); }
    public Object guidesAuthorDiscovery(Map<String, ?> params) { return request("steam-guides-author-discovery", params); }
    public Object guidesDiscovery(Map<String, ?> params) { return request("steam-guides-discovery", params); }
    public Object guidesFeatured(Map<String, ?> params) { return request("steam-guides-featured", params); }
    public Object guide(Map<String, ?> params) { return request("steam-guide", params); }
    public Object guideComments(Map<String, ?> params) { return request("steam-guide-comments", params); }
    public Object items(Map<String, ?> params) { return request("steam-items", params); }
    public Object news(Map<String, ?> params) { return request("steam-news", params); }
    public Object package_(Map<String, ?> params) { return request("steam-package", params); }
    public Object players(Map<String, ?> params) { return request("steam-players", params); }
    public Object reviews(Map<String, ?> params) { return request("steam-reviews", params); }
    public Object reviewsHistogram(Map<String, ?> params) { return request("steam-reviews-histogram", params); }
    public Object search(Map<String, ?> params) { return request("steam-search", params); }
    public Object searchResults(Map<String, ?> params) { return request("steam-search-results", params); }
    public Object steamspy(Map<String, ?> params) { return request("steam-steamspy", params); }
    public Object tags(Map<String, ?> params) { return request("steam-tags", params); }
    public Object tagsList(Map<String, ?> params) { return request("steam-tags-list", params); }
    public Object topSellers(Map<String, ?> params) { return request("steam-top-sellers", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
