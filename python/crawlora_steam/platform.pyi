from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSteamTopSellersResponseDoc = TypedDict('ModelSteamTopSellersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamTopSellersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamTopSellersResponse = TypedDict('ModelSteamTopSellersResponse', {
    'count': NotRequired[int],
    'country_code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'ranks': NotRequired[list[ModelSteamTopSellerRank]],
    'source_url': NotRequired[str],
    'start_date_unix': NotRequired[int],
}, total=False)

ModelSteamTopSellerRank = TypedDict('ModelSteamTopSellerRank', {
    'appid': NotRequired[int],
    'item': NotRequired[ModelSteamCategoryItem],
    'rank': NotRequired[int],
}, total=False)

ModelSteamCategoryItem = TypedDict('ModelSteamCategoryItem', {
    'appid': NotRequired[int],
    'developers': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'platforms': NotRequired[ModelSteamPlatforms],
    'price_overview': NotRequired[ModelSteamPrice],
    'publishers': NotRequired[list[str]],
    'release_date_unix': NotRequired[int],
    'review_count': NotRequired[int],
    'review_percent_positive': NotRequired[int],
    'review_summary': NotRequired[str],
    'short_description': NotRequired[str],
    'tags': NotRequired[list[ModelSteamWeightedTag]],
    'type': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelSteamWeightedTag = TypedDict('ModelSteamWeightedTag', {
    'tagid': NotRequired[int],
    'weight': NotRequired[int],
}, total=False)

ModelSteamPrice = TypedDict('ModelSteamPrice', {
    'currency': NotRequired[str],
    'discount_percent': NotRequired[int],
    'final': NotRequired[int],
    'final_formatted': NotRequired[str],
    'initial': NotRequired[int],
    'initial_formatted': NotRequired[str],
}, total=False)

ModelSteamPlatforms = TypedDict('ModelSteamPlatforms', {
    'linux': NotRequired[bool],
    'mac': NotRequired[bool],
    'windows': NotRequired[bool],
}, total=False)

ModelSteamTagsListResponseDoc = TypedDict('ModelSteamTagsListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamTagsListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamTagsListResponse = TypedDict('ModelSteamTagsListResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'language': NotRequired[str],
    'source_url': NotRequired[str],
    'tags': NotRequired[list[ModelSteamTagEntry]],
}, total=False)

ModelSteamTagEntry = TypedDict('ModelSteamTagEntry', {
    'name': NotRequired[str],
    'tagid': NotRequired[int],
}, total=False)

ModelSteamSearchResultsResponseDoc = TypedDict('ModelSteamSearchResultsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamSearchResultsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamSearchResultsResponse = TypedDict('ModelSteamSearchResultsResponse', {
    'count': NotRequired[int],
    'results': NotRequired[list[ModelSteamSearchResultRow]],
    'source_url': NotRequired[str],
    'start': NotRequired[int],
    'term': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSteamSearchResultRow = TypedDict('ModelSteamSearchResultRow', {
    'appid': NotRequired[str],
    'bundleid': NotRequired[str],
    'discount_pct': NotRequired[str],
    'name': NotRequired[str],
    'packageid': NotRequired[str],
    'platforms': NotRequired[ModelSteamPlatforms],
    'price': NotRequired[str],
    'release_date': NotRequired[str],
    'review_summary': NotRequired[str],
    'tag_ids': NotRequired[list[int]],
    'url': NotRequired[str],
}, total=False)

ModelSteamSteamspyResponseDoc = TypedDict('ModelSteamSteamspyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamSteamSpyResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamSteamSpyResponse = TypedDict('ModelSteamSteamSpyResponse', {
    'appid': NotRequired[int],
    'average_2weeks': NotRequired[int],
    'average_forever': NotRequired[int],
    'ccu': NotRequired[int],
    'developer': NotRequired[str],
    'discount': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'genre': NotRequired[str],
    'initialprice': NotRequired[str],
    'languages': NotRequired[str],
    'median_2weeks': NotRequired[int],
    'median_forever': NotRequired[int],
    'name': NotRequired[str],
    'negative': NotRequired[int],
    'owners': NotRequired[str],
    'positive': NotRequired[int],
    'price': NotRequired[str],
    'publisher': NotRequired[str],
    'source': NotRequired[str],
    'source_url': NotRequired[str],
    'tags': NotRequired[dict[str, int]],
    'userscore': NotRequired[int],
}, total=False)

ModelSteamSearchResponseDoc = TypedDict('ModelSteamSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamSearchResponse = TypedDict('ModelSteamSearchResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelSteamSearchItem]],
    'source_url': NotRequired[str],
    'term': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSteamSearchItem = TypedDict('ModelSteamSearchItem', {
    'controller_support': NotRequired[str],
    'id': NotRequired[int],
    'metascore': NotRequired[str],
    'name': NotRequired[str],
    'platforms': NotRequired[ModelSteamPlatforms],
    'price': NotRequired[ModelSteamPrice],
    'streamingvideo': NotRequired[bool],
    'tiny_image': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSteamHistogramResponseDoc = TypedDict('ModelSteamHistogramResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamReviewsHistogramResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamReviewsHistogramResponse = TypedDict('ModelSteamReviewsHistogramResponse', {
    'appid': NotRequired[str],
    'count_all_reviews': NotRequired[int],
    'end_date': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'recent': NotRequired[list[ModelSteamHistogramBucket]],
    'rollup_type': NotRequired[str],
    'rollups': NotRequired[list[ModelSteamHistogramBucket]],
    'source_url': NotRequired[str],
    'start_date': NotRequired[int],
}, total=False)

ModelSteamHistogramBucket = TypedDict('ModelSteamHistogramBucket', {
    'date': NotRequired[int],
    'recommendations_down': NotRequired[int],
    'recommendations_up': NotRequired[int],
}, total=False)

ModelSteamReviewsResponseDoc = TypedDict('ModelSteamReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamReviewsResponse = TypedDict('ModelSteamReviewsResponse', {
    'appid': NotRequired[str],
    'count': NotRequired[int],
    'cursor': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'query_summary': NotRequired[ModelSteamReviewSummary],
    'reviews': NotRequired[list[ModelSteamReview]],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamReview = TypedDict('ModelSteamReview', {
    'author': NotRequired[ModelSteamReviewAuthor],
    'comment_count': NotRequired[int],
    'language': NotRequired[str],
    'received_for_free': NotRequired[bool],
    'recommendation_id': NotRequired[str],
    'review': NotRequired[str],
    'steam_purchase': NotRequired[bool],
    'timestamp_created': NotRequired[int],
    'timestamp_updated': NotRequired[int],
    'voted_up': NotRequired[bool],
    'votes_funny': NotRequired[int],
    'votes_up': NotRequired[int],
    'weighted_vote_score': NotRequired[str],
    'written_during_early_access': NotRequired[bool],
}, total=False)

ModelSteamReviewAuthor = TypedDict('ModelSteamReviewAuthor', {
    'last_played': NotRequired[int],
    'num_games_owned': NotRequired[int],
    'num_reviews': NotRequired[int],
    'playtime_at_review': NotRequired[int],
    'playtime_forever': NotRequired[int],
    'playtime_last_two_weeks': NotRequired[int],
    'steamid': NotRequired[str],
}, total=False)

ModelSteamReviewSummary = TypedDict('ModelSteamReviewSummary', {
    'num_reviews': NotRequired[int],
    'review_score': NotRequired[int],
    'review_score_desc': NotRequired[str],
    'total_negative': NotRequired[int],
    'total_positive': NotRequired[int],
    'total_reviews': NotRequired[int],
}, total=False)

ModelSteamPlayersResponseDoc = TypedDict('ModelSteamPlayersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamPlayersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamPlayersResponse = TypedDict('ModelSteamPlayersResponse', {
    'appid': NotRequired[str],
    'player_count': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamPackageResponseDoc = TypedDict('ModelSteamPackageResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamPackageDetails],
    'msg': NotRequired[str],
}, total=False)

ModelSteamPackageDetails = TypedDict('ModelSteamPackageDetails', {
    'apps': NotRequired[list[ModelSteamIdname]],
    'extras': NotRequired[dict[str, Any]],
    'header_image': NotRequired[str],
    'name': NotRequired[str],
    'packageid': NotRequired[int],
    'platforms': NotRequired[ModelSteamPlatforms],
    'price': NotRequired[ModelSteamPackagePrice],
    'release_date': NotRequired[ModelSteamAppRelease],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamAppRelease = TypedDict('ModelSteamAppRelease', {
    'coming_soon': NotRequired[bool],
    'date': NotRequired[str],
}, total=False)

ModelSteamPackagePrice = TypedDict('ModelSteamPackagePrice', {
    'currency': NotRequired[str],
    'discount_percent': NotRequired[int],
    'final': NotRequired[int],
    'individual': NotRequired[int],
    'initial': NotRequired[int],
}, total=False)

ModelSteamIdname = TypedDict('ModelSteamIdname', {
    'description': NotRequired[str],
    'id': NotRequired[str],
}, total=False)

ModelSteamNewsResponseDoc = TypedDict('ModelSteamNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamNewsResponse = TypedDict('ModelSteamNewsResponse', {
    'appid': NotRequired[str],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelSteamNewsItem]],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamNewsItem = TypedDict('ModelSteamNewsItem', {
    'author': NotRequired[str],
    'contents': NotRequired[str],
    'date': NotRequired[int],
    'feedlabel': NotRequired[str],
    'feedname': NotRequired[str],
    'gid': NotRequired[str],
    'is_external_url': NotRequired[bool],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamItemsResponseDoc = TypedDict('ModelSteamItemsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamItemsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamItemsResponse = TypedDict('ModelSteamItemsResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelSteamCategoryItem]],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamGuideCommentsResponseDoc = TypedDict('ModelSteamGuideCommentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamGuideCommentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamGuideCommentsResponse = TypedDict('ModelSteamGuideCommentsResponse', {
    'comments': NotRequired[list[ModelSteamGuideComment]],
    'count': NotRequired[int],
    'guide_id': NotRequired[str],
    'has_upvoted': NotRequired[int],
    'owner_id': NotRequired[str],
    'page_size': NotRequired[str],
    'source_url': NotRequired[str],
    'start': NotRequired[int],
    'thread_name': NotRequired[str],
    'time_last_post': NotRequired[int],
    'total': NotRequired[int],
    'upvotes': NotRequired[int],
}, total=False)

ModelSteamGuideComment = TypedDict('ModelSteamGuideComment', {
    'author': NotRequired[str],
    'author_id': NotRequired[str],
    'avatar_url': NotRequired[str],
    'html': NotRequired[str],
    'id': NotRequired[str],
    'posted_at': NotRequired[str],
    'profile_url': NotRequired[str],
    'text': NotRequired[str],
    'timestamp': NotRequired[int],
}, total=False)

ModelSteamGuideDetailResponseDoc = TypedDict('ModelSteamGuideDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamGuideDetail],
    'msg': NotRequired[str],
}, total=False)

ModelSteamGuideDetail = TypedDict('ModelSteamGuideDetail', {
    'appid': NotRequired[str],
    'author': NotRequired[str],
    'description': NotRequired[str],
    'description_html': NotRequired[str],
    'id': NotRequired[str],
    'metadata': NotRequired[dict[str, str]],
    'owner_id': NotRequired[str],
    'sections': NotRequired[list[ModelSteamGuideSection]],
    'tags': NotRequired[list[ModelSteamGuideTag]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamGuideTag = TypedDict('ModelSteamGuideTag', {
    'group': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamGuideSection = TypedDict('ModelSteamGuideSection', {
    'html': NotRequired[str],
    'id': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSteamGuideFeaturedResponseDoc = TypedDict('ModelSteamGuideFeaturedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamGuideFeaturedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamGuideFeaturedResponse = TypedDict('ModelSteamGuideFeaturedResponse', {
    'guides': NotRequired[list[ModelSteamGuideCard]],
    'guides_created': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamGuideCard = TypedDict('ModelSteamGuideCard', {
    'app_name': NotRequired[str],
    'appid': NotRequired[str],
    'author': NotRequired[str],
    'author_url': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamGuideDiscoveryResponseDoc = TypedDict('ModelSteamGuideDiscoveryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamGuideDiscoveryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamGuideDiscoveryResponse = TypedDict('ModelSteamGuideDiscoveryResponse', {
    'appid': NotRequired[str],
    'categories': NotRequired[list[ModelSteamGuideFilterValue]],
    'interface_languages': NotRequired[list[ModelSteamGuideFilterValue]],
    'languages': NotRequired[list[ModelSteamGuideFilterValue]],
    'page_sizes': NotRequired[list[int]],
    'sorts': NotRequired[list[str]],
    'source_url': NotRequired[str],
    'tags': NotRequired[list[ModelSteamGuideFilterValue]],
    'total_categories': NotRequired[int],
}, total=False)

ModelSteamGuideFilterValue = TypedDict('ModelSteamGuideFilterValue', {
    'count': NotRequired[int],
    'group': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelSteamGuideAuthorDiscoveryResponseDoc = TypedDict('ModelSteamGuideAuthorDiscoveryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamGuideAuthorDiscoveryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamGuideAuthorDiscoveryResponse = TypedDict('ModelSteamGuideAuthorDiscoveryResponse', {
    'apps': NotRequired[list[ModelSteamGuideAuthorApp]],
    'interface_languages': NotRequired[list[ModelSteamGuideFilterValue]],
    'page_sizes': NotRequired[list[int]],
    'profile': NotRequired[str],
    'source_url': NotRequired[str],
    'views': NotRequired[list[ModelSteamGuideAuthorView]],
}, total=False)

ModelSteamGuideAuthorView = TypedDict('ModelSteamGuideAuthorView', {
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelSteamGuideAuthorApp = TypedDict('ModelSteamGuideAuthorApp', {
    'appid': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSteamGuideAuthorResponseDoc = TypedDict('ModelSteamGuideAuthorResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamGuideAuthorListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamGuideAuthorListResponse = TypedDict('ModelSteamGuideAuthorListResponse', {
    'appid': NotRequired[str],
    'count': NotRequired[int],
    'guides': NotRequired[list[ModelSteamGuideCard]],
    'has_next_page': NotRequired[bool],
    'has_previous_page': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'profile': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
    'view': NotRequired[str],
}, total=False)

ModelSteamGuidesResponseDoc = TypedDict('ModelSteamGuidesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamGuideListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamGuideListResponse = TypedDict('ModelSteamGuideListResponse', {
    'appid': NotRequired[str],
    'count': NotRequired[int],
    'guides': NotRequired[list[ModelSteamGuideCard]],
    'has_next_page': NotRequired[bool],
    'has_previous_page': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'term': NotRequired[str],
    'total_pages': NotRequired[int],
}, total=False)

ModelSteamFeaturedCategoriesResponseDoc = TypedDict('ModelSteamFeaturedCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamFeaturedCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamFeaturedCategoriesResponse = TypedDict('ModelSteamFeaturedCategoriesResponse', {
    'coming_soon': NotRequired[ModelSteamFeaturedBucket],
    'extras': NotRequired[dict[str, Any]],
    'new_releases': NotRequired[ModelSteamFeaturedBucket],
    'source_url': NotRequired[str],
    'specials': NotRequired[ModelSteamFeaturedBucket],
    'top_sellers': NotRequired[ModelSteamFeaturedBucket],
}, total=False)

ModelSteamFeaturedBucket = TypedDict('ModelSteamFeaturedBucket', {
    'count': NotRequired[int],
    'id': NotRequired[str],
    'items': NotRequired[list[ModelSteamFeaturedItem]],
    'name': NotRequired[str],
}, total=False)

ModelSteamFeaturedItem = TypedDict('ModelSteamFeaturedItem', {
    'currency': NotRequired[str],
    'discount_percent': NotRequired[int],
    'discounted': NotRequired[bool],
    'final_price': NotRequired[int],
    'header_image': NotRequired[str],
    'id': NotRequired[int],
    'linux_available': NotRequired[bool],
    'mac_available': NotRequired[bool],
    'name': NotRequired[str],
    'original_price': NotRequired[int],
    'type': NotRequired[int],
    'windows_available': NotRequired[bool],
}, total=False)

ModelSteamFeaturedResponseDoc = TypedDict('ModelSteamFeaturedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamFeaturedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamFeaturedResponse = TypedDict('ModelSteamFeaturedResponse', {
    'extras': NotRequired[dict[str, Any]],
    'featured_linux': NotRequired[list[ModelSteamFeaturedItem]],
    'featured_mac': NotRequired[list[ModelSteamFeaturedItem]],
    'featured_win': NotRequired[list[ModelSteamFeaturedItem]],
    'large_capsules': NotRequired[list[ModelSteamFeaturedItem]],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamCommunityRecommendationsResponseDoc = TypedDict('ModelSteamCommunityRecommendationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamCommunityRecommendationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamCommunityRecommendationsResponse = TypedDict('ModelSteamCommunityRecommendationsResponse', {
    'count': NotRequired[int],
    'review_filter': NotRequired[str],
    'reviews': NotRequired[list[ModelSteamCommunityReview]],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamCommunityReview = TypedDict('ModelSteamCommunityReview', {
    'appid': NotRequired[str],
    'author_name': NotRequired[str],
    'author_profile_url': NotRequired[str],
    'helpful': NotRequired[str],
    'playtime': NotRequired[str],
    'recommendation_id': NotRequired[str],
    'review_excerpt': NotRequired[str],
    'review_url': NotRequired[str],
}, total=False)

ModelSteamTopReleasesResponseDoc = TypedDict('ModelSteamTopReleasesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamTopReleasesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamTopReleasesResponse = TypedDict('ModelSteamTopReleasesResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'pages': NotRequired[list[ModelSteamTopReleasePage]],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamTopReleasePage = TypedDict('ModelSteamTopReleasePage', {
    'appids': NotRequired[list[int]],
    'name': NotRequired[str],
    'start_of_month_unix': NotRequired[int],
    'url_path': NotRequired[str],
}, total=False)

ModelSteamChartResponseDoc = TypedDict('ModelSteamChartResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamChartResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamChartResponse = TypedDict('ModelSteamChartResponse', {
    'chart': NotRequired[str],
    'count': NotRequired[int],
    'enriched': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'ranks': NotRequired[list[ModelSteamChartRank]],
    'source_url': NotRequired[str],
    'updated_unix': NotRequired[int],
}, total=False)

ModelSteamChartRank = TypedDict('ModelSteamChartRank', {
    'appid': NotRequired[int],
    'concurrent_in_game': NotRequired[int],
    'last_week_rank': NotRequired[int],
    'name': NotRequired[str],
    'peak_in_game': NotRequired[int],
    'rank': NotRequired[int],
    'review_summary': NotRequired[str],
}, total=False)

ModelSteamCategoryBrowseResponseDoc = TypedDict('ModelSteamCategoryBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamCategoryBrowseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamCategoryBrowseResponse = TypedDict('ModelSteamCategoryBrowseResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelSteamCategoryItem]],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'start': NotRequired[int],
    'tag_id': NotRequired[int],
    'tag_name': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSteamAppResponseDoc = TypedDict('ModelSteamAppResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamAppDetails],
    'msg': NotRequired[str],
}, total=False)

ModelSteamAppDetails = TypedDict('ModelSteamAppDetails', {
    'achievements_total': NotRequired[int],
    'appid': NotRequired[int],
    'background': NotRequired[str],
    'capsule_image': NotRequired[str],
    'categories': NotRequired[list[ModelSteamIdname]],
    'content_descriptor_ids': NotRequired[list[int]],
    'controller_support': NotRequired[str],
    'developers': NotRequired[list[str]],
    'dlc': NotRequired[list[int]],
    'extras': NotRequired[dict[str, Any]],
    'genres': NotRequired[list[ModelSteamIdname]],
    'header_image': NotRequired[str],
    'is_free': NotRequired[bool],
    'metacritic': NotRequired[ModelSteamMetacritic],
    'movies': NotRequired[int],
    'name': NotRequired[str],
    'packages': NotRequired[list[int]],
    'platforms': NotRequired[ModelSteamPlatforms],
    'price_overview': NotRequired[ModelSteamPrice],
    'publishers': NotRequired[list[str]],
    'recommendations': NotRequired[int],
    'release_date': NotRequired[ModelSteamAppRelease],
    'required_age': NotRequired[int],
    'screenshots': NotRequired[int],
    'short_description': NotRequired[str],
    'source_url': NotRequired[str],
    'supported_languages': NotRequired[str],
    'type': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelSteamMetacritic = TypedDict('ModelSteamMetacritic', {
    'score': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelSteamAchievementsResponseDoc = TypedDict('ModelSteamAchievementsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamAchievementsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSteamAchievementsResponse = TypedDict('ModelSteamAchievementsResponse', {
    'achievements': NotRequired[list[ModelSteamGlobalAchievement]],
    'appid': NotRequired[str],
    'count': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelSteamGlobalAchievement = TypedDict('ModelSteamGlobalAchievement', {
    'name': NotRequired[str],
    'percent': NotRequired[float],
}, total=False)

SteamAchievementsResponse = ModelSteamAchievementsResponseDoc
SteamAchievementsParams = TypedDict('SteamAchievementsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
}, total=False)

SteamAppResponse = ModelSteamAppResponseDoc
SteamAppParams = TypedDict('SteamAppParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filters': NotRequired[str],
}, total=False)

SteamCategoryResponse = ModelSteamCategoryBrowseResponseDoc
SteamCategoryParams = TypedDict('SteamCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'free': NotRequired[bool],
    'released_only': NotRequired[bool],
    'coming_soon_only': NotRequired[bool],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsConcurrentResponse = ModelSteamChartResponseDoc
SteamChartsConcurrentParams = TypedDict('SteamChartsConcurrentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'enrich': NotRequired[bool],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsMostPlayedResponse = ModelSteamChartResponseDoc
SteamChartsMostPlayedParams = TypedDict('SteamChartsMostPlayedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'enrich': NotRequired[bool],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsTopReleasesResponse = ModelSteamTopReleasesResponseDoc
SteamChartsTopReleasesParams = TypedDict('SteamChartsTopReleasesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SteamCommunityRecommendationsResponse = ModelSteamCommunityRecommendationsResponseDoc
SteamCommunityRecommendationsParams = TypedDict('SteamCommunityRecommendationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'review_filter': NotRequired[Literal['helpful', 'recent', 'funny']],
    'playtime_min': NotRequired[int],
    'playtime_max': NotRequired[int],
    'review_language': NotRequired[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamFeaturedResponse = ModelSteamFeaturedResponseDoc
SteamFeaturedParams = TypedDict('SteamFeaturedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamFeaturedCategoriesResponse = ModelSteamFeaturedCategoriesResponseDoc
SteamFeaturedCategoriesParams = TypedDict('SteamFeaturedCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamGuidesResponse = ModelSteamGuidesResponseDoc
SteamGuidesParams = TypedDict('SteamGuidesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
    'term': NotRequired[str],
    'sort': NotRequired[Literal['home', 'trend', 'toprated', 'mostrecent']],
    'language': NotRequired[Literal['Bulgarian', 'schinese', 'tchinese', 'Czech', 'Danish', 'Dutch', 'English', 'Finnish', 'French', 'German', 'Greek', 'Hungarian', 'Italian', 'Japanese', 'Korean', 'Norwegian', 'Polish', 'Portuguese', 'brazilian', 'Romanian', 'Russian', 'Spanish', 'Swedish', 'Thai', 'Turkish', 'Ukrainian', 'latam', 'vietnamese']],
    'locale': NotRequired[Literal['schinese', 'tchinese', 'japanese', 'koreana', 'thai', 'indonesian', 'malay', 'bulgarian', 'czech', 'danish', 'german', 'spanish', 'latam', 'greek', 'french', 'italian', 'hungarian', 'dutch', 'norwegian', 'polish', 'portuguese', 'brazilian', 'romanian', 'russian', 'finnish', 'swedish', 'turkish', 'vietnamese', 'ukrainian']],
    'category': NotRequired[list[Literal['Achievements', 'Characters', 'Classes', 'Co-op', 'Crafting', 'Game Modes', 'Gameplay Basics', 'Loot', 'Maps or Levels', 'Modding or Configuration', 'Multiplayer', 'Secrets', 'Story or Lore', 'Trading', 'Walkthroughs', 'Weapons', 'Workshop']]],
    'tag': NotRequired[list[str]],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[9, 18, 30]],
}, total=False)

SteamGuidesAuthorResponse = ModelSteamGuideAuthorResponseDoc
SteamGuidesAuthorParams = TypedDict('SteamGuidesAuthorParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'profile': Required[str],
    'view': NotRequired[Literal['items', 'favorited']],
    'appid': NotRequired[str],
    'locale': NotRequired[Literal['schinese', 'tchinese', 'japanese', 'koreana', 'thai', 'indonesian', 'malay', 'bulgarian', 'czech', 'danish', 'german', 'spanish', 'latam', 'greek', 'french', 'italian', 'hungarian', 'dutch', 'norwegian', 'polish', 'portuguese', 'brazilian', 'romanian', 'russian', 'finnish', 'swedish', 'turkish', 'vietnamese', 'ukrainian']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[9, 18, 30]],
}, total=False)

SteamGuidesAuthorDiscoveryResponse = ModelSteamGuideAuthorDiscoveryResponseDoc
SteamGuidesAuthorDiscoveryParams = TypedDict('SteamGuidesAuthorDiscoveryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'profile': Required[str],
}, total=False)

SteamGuidesDiscoveryResponse = ModelSteamGuideDiscoveryResponseDoc
SteamGuidesDiscoveryParams = TypedDict('SteamGuidesDiscoveryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
}, total=False)

SteamGuidesFeaturedResponse = ModelSteamGuideFeaturedResponseDoc
SteamGuidesFeaturedParams = TypedDict('SteamGuidesFeaturedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SteamGuideResponse = ModelSteamGuideDetailResponseDoc
SteamGuideParams = TypedDict('SteamGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

SteamGuideCommentsResponse = ModelSteamGuideCommentsResponseDoc
SteamGuideCommentsParams = TypedDict('SteamGuideCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'owner_id': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

SteamItemsResponse = ModelSteamItemsResponseDoc
SteamItemsParams = TypedDict('SteamItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appids': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'include': NotRequired[str],
}, total=False)

SteamNewsResponse = ModelSteamNewsResponseDoc
SteamNewsParams = TypedDict('SteamNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
    'count': NotRequired[int],
    'maxlength': NotRequired[int],
}, total=False)

SteamPackageResponse = ModelSteamPackageResponseDoc
SteamPackageParams = TypedDict('SteamPackageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'packageid': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamPlayersResponse = ModelSteamPlayersResponseDoc
SteamPlayersParams = TypedDict('SteamPlayersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
}, total=False)

SteamReviewsResponse = ModelSteamReviewsResponseDoc
SteamReviewsParams = TypedDict('SteamReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
    'filter': NotRequired[Literal['recent', 'updated', 'all']],
    'language': NotRequired[str],
    'review_type': NotRequired[Literal['all', 'positive', 'negative']],
    'purchase_type': NotRequired[Literal['all', 'steam', 'non_steam_purchase']],
    'day_range': NotRequired[int],
    'num_per_page': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

SteamReviewsHistogramResponse = ModelSteamHistogramResponseDoc
SteamReviewsHistogramParams = TypedDict('SteamReviewsHistogramParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
    'language': NotRequired[str],
}, total=False)

SteamSearchResponse = ModelSteamSearchResponseDoc
SteamSearchParams = TypedDict('SteamSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamSearchResultsResponse = ModelSteamSearchResultsResponseDoc
SteamSearchResultsParams = TypedDict('SteamSearchResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'sort_by': NotRequired[Literal['Relevance', 'Released_DESC', 'Name_ASC', 'Price_ASC', 'Price_DESC', 'Reviews_DESC']],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamSteamspyResponse = ModelSteamSteamspyResponseDoc
SteamSteamspyParams = TypedDict('SteamSteamspyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
}, total=False)

SteamTagsResponse = ModelSteamSearchResultsResponseDoc
SteamTagsParams = TypedDict('SteamTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tags': NotRequired[str],
    'untags': NotRequired[str],
    'category1': NotRequired[str],
    'category2': NotRequired[str],
    'category3': NotRequired[str],
    'os': NotRequired[str],
    'maxprice': NotRequired[str],
    'specials': NotRequired[bool],
    'hidef2p': NotRequired[bool],
    'deck_compatibility': NotRequired[Literal['1', '2', '3']],
    'vrsupport': NotRequired[str],
    'filter': NotRequired[Literal['globaltopsellers', 'topsellers', 'popularnew', 'comingsoon']],
    'supportedlang': NotRequired[str],
    'sort_by': NotRequired[Literal['Relevance', 'Released_DESC', 'Name_ASC', 'Price_ASC', 'Price_DESC', 'Reviews_DESC']],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamTagsListResponse = ModelSteamTagsListResponseDoc
SteamTagsListParams = TypedDict('SteamTagsListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'l': NotRequired[str],
}, total=False)

SteamTopSellersResponse = ModelSteamTopSellersResponseDoc
SteamTopSellersParams = TypedDict('SteamTopSellersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'start_date': NotRequired[int],
}, total=False)

class SteamGroup:
    @overload
    def achievements(self, **params: Unpack[SteamAchievementsStreamParams]) -> BinaryIO: ...
    @overload
    def achievements(self, **params: Unpack[SteamAchievementsTextResponseParams]) -> str: ...
    @overload
    def achievements(self, **params: Unpack[SteamAchievementsDefaultParams]) -> SteamAchievementsResponse: ...
    @overload
    def app(self, **params: Unpack[SteamAppStreamParams]) -> BinaryIO: ...
    @overload
    def app(self, **params: Unpack[SteamAppTextResponseParams]) -> str: ...
    @overload
    def app(self, **params: Unpack[SteamAppDefaultParams]) -> SteamAppResponse: ...
    @overload
    def category(self, **params: Unpack[SteamCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[SteamCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[SteamCategoryDefaultParams]) -> SteamCategoryResponse: ...
    @overload
    def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentStreamParams]) -> BinaryIO: ...
    @overload
    def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentTextResponseParams]) -> str: ...
    @overload
    def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentDefaultParams]) -> SteamChartsConcurrentResponse: ...
    @overload
    def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedStreamParams]) -> BinaryIO: ...
    @overload
    def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedTextResponseParams]) -> str: ...
    @overload
    def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedDefaultParams]) -> SteamChartsMostPlayedResponse: ...
    @overload
    def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesStreamParams]) -> BinaryIO: ...
    @overload
    def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesTextResponseParams]) -> str: ...
    @overload
    def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesDefaultParams]) -> SteamChartsTopReleasesResponse: ...
    @overload
    def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsTextResponseParams]) -> str: ...
    @overload
    def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsDefaultParams]) -> SteamCommunityRecommendationsResponse: ...
    @overload
    def featured(self, **params: Unpack[SteamFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def featured(self, **params: Unpack[SteamFeaturedTextResponseParams]) -> str: ...
    @overload
    def featured(self, **params: Unpack[SteamFeaturedDefaultParams]) -> SteamFeaturedResponse: ...
    @overload
    def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesTextResponseParams]) -> str: ...
    @overload
    def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesDefaultParams]) -> SteamFeaturedCategoriesResponse: ...
    @overload
    def guides(self, **params: Unpack[SteamGuidesStreamParams]) -> BinaryIO: ...
    @overload
    def guides(self, **params: Unpack[SteamGuidesTextResponseParams]) -> str: ...
    @overload
    def guides(self, **params: Unpack[SteamGuidesDefaultParams]) -> SteamGuidesResponse: ...
    @overload
    def guides_author(self, **params: Unpack[SteamGuidesAuthorStreamParams]) -> BinaryIO: ...
    @overload
    def guides_author(self, **params: Unpack[SteamGuidesAuthorTextResponseParams]) -> str: ...
    @overload
    def guides_author(self, **params: Unpack[SteamGuidesAuthorDefaultParams]) -> SteamGuidesAuthorResponse: ...
    @overload
    def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryTextResponseParams]) -> str: ...
    @overload
    def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryDefaultParams]) -> SteamGuidesAuthorDiscoveryResponse: ...
    @overload
    def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryTextResponseParams]) -> str: ...
    @overload
    def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryDefaultParams]) -> SteamGuidesDiscoveryResponse: ...
    @overload
    def guides_featured(self, **params: Unpack[SteamGuidesFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def guides_featured(self, **params: Unpack[SteamGuidesFeaturedTextResponseParams]) -> str: ...
    @overload
    def guides_featured(self, **params: Unpack[SteamGuidesFeaturedDefaultParams]) -> SteamGuidesFeaturedResponse: ...
    @overload
    def guide(self, **params: Unpack[SteamGuideStreamParams]) -> BinaryIO: ...
    @overload
    def guide(self, **params: Unpack[SteamGuideTextResponseParams]) -> str: ...
    @overload
    def guide(self, **params: Unpack[SteamGuideDefaultParams]) -> SteamGuideResponse: ...
    @overload
    def guide_comments(self, **params: Unpack[SteamGuideCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def guide_comments(self, **params: Unpack[SteamGuideCommentsTextResponseParams]) -> str: ...
    @overload
    def guide_comments(self, **params: Unpack[SteamGuideCommentsDefaultParams]) -> SteamGuideCommentsResponse: ...
    @overload
    def items(self, **params: Unpack[SteamItemsStreamParams]) -> BinaryIO: ...
    @overload
    def items(self, **params: Unpack[SteamItemsTextResponseParams]) -> str: ...
    @overload
    def items(self, **params: Unpack[SteamItemsDefaultParams]) -> SteamItemsResponse: ...
    @overload
    def news(self, **params: Unpack[SteamNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[SteamNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[SteamNewsDefaultParams]) -> SteamNewsResponse: ...
    @overload
    def package(self, **params: Unpack[SteamPackageStreamParams]) -> BinaryIO: ...
    @overload
    def package(self, **params: Unpack[SteamPackageTextResponseParams]) -> str: ...
    @overload
    def package(self, **params: Unpack[SteamPackageDefaultParams]) -> SteamPackageResponse: ...
    @overload
    def players(self, **params: Unpack[SteamPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def players(self, **params: Unpack[SteamPlayersTextResponseParams]) -> str: ...
    @overload
    def players(self, **params: Unpack[SteamPlayersDefaultParams]) -> SteamPlayersResponse: ...
    @overload
    def reviews(self, **params: Unpack[SteamReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[SteamReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[SteamReviewsDefaultParams]) -> SteamReviewsResponse: ...
    @overload
    def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramStreamParams]) -> BinaryIO: ...
    @overload
    def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramTextResponseParams]) -> str: ...
    @overload
    def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramDefaultParams]) -> SteamReviewsHistogramResponse: ...
    @overload
    def search(self, **params: Unpack[SteamSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SteamSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SteamSearchDefaultParams]) -> SteamSearchResponse: ...
    @overload
    def search_results(self, **params: Unpack[SteamSearchResultsStreamParams]) -> BinaryIO: ...
    @overload
    def search_results(self, **params: Unpack[SteamSearchResultsTextResponseParams]) -> str: ...
    @overload
    def search_results(self, **params: Unpack[SteamSearchResultsDefaultParams]) -> SteamSearchResultsResponse: ...
    @overload
    def steamspy(self, **params: Unpack[SteamSteamspyStreamParams]) -> BinaryIO: ...
    @overload
    def steamspy(self, **params: Unpack[SteamSteamspyTextResponseParams]) -> str: ...
    @overload
    def steamspy(self, **params: Unpack[SteamSteamspyDefaultParams]) -> SteamSteamspyResponse: ...
    @overload
    def tags(self, **params: Unpack[SteamTagsStreamParams]) -> BinaryIO: ...
    @overload
    def tags(self, **params: Unpack[SteamTagsTextResponseParams]) -> str: ...
    @overload
    def tags(self, **params: Unpack[SteamTagsDefaultParams]) -> SteamTagsResponse: ...
    @overload
    def tags_list(self, **params: Unpack[SteamTagsListStreamParams]) -> BinaryIO: ...
    @overload
    def tags_list(self, **params: Unpack[SteamTagsListTextResponseParams]) -> str: ...
    @overload
    def tags_list(self, **params: Unpack[SteamTagsListDefaultParams]) -> SteamTagsListResponse: ...
    @overload
    def top_sellers(self, **params: Unpack[SteamTopSellersStreamParams]) -> BinaryIO: ...
    @overload
    def top_sellers(self, **params: Unpack[SteamTopSellersTextResponseParams]) -> str: ...
    @overload
    def top_sellers(self, **params: Unpack[SteamTopSellersDefaultParams]) -> SteamTopSellersResponse: ...

OperationId = Literal[
    'steam-achievements',
    'steam-app',
    'steam-category',
    'steam-charts-concurrent',
    'steam-charts-most-played',
    'steam-charts-top-releases',
    'steam-community-recommendations',
    'steam-featured',
    'steam-featured-categories',
    'steam-guides',
    'steam-guides-author',
    'steam-guides-author-discovery',
    'steam-guides-discovery',
    'steam-guides-featured',
    'steam-guide',
    'steam-guide-comments',
    'steam-items',
    'steam-news',
    'steam-package',
    'steam-players',
    'steam-reviews',
    'steam-reviews-histogram',
    'steam-search',
    'steam-search-results',
    'steam-steamspy',
    'steam-tags',
    'steam-tags-list',
    'steam-top-sellers',
]

class CrawloraClient:
    steam: SteamGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-achievements'],
        params: SteamAchievementsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamAchievementsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-app'],
        params: SteamAppParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamAppResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-category'],
        params: SteamCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-charts-concurrent'],
        params: SteamChartsConcurrentParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamChartsConcurrentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-charts-most-played'],
        params: SteamChartsMostPlayedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamChartsMostPlayedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-charts-top-releases'],
        params: SteamChartsTopReleasesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamChartsTopReleasesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-community-recommendations'],
        params: SteamCommunityRecommendationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamCommunityRecommendationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-featured'],
        params: SteamFeaturedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamFeaturedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-featured-categories'],
        params: SteamFeaturedCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamFeaturedCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-guides'],
        params: SteamGuidesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-guides-author'],
        params: SteamGuidesAuthorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesAuthorResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-guides-author-discovery'],
        params: SteamGuidesAuthorDiscoveryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesAuthorDiscoveryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-guides-discovery'],
        params: SteamGuidesDiscoveryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesDiscoveryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-guides-featured'],
        params: SteamGuidesFeaturedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesFeaturedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-guide'],
        params: SteamGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-guide-comments'],
        params: SteamGuideCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuideCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-items'],
        params: SteamItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-news'],
        params: SteamNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-package'],
        params: SteamPackageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamPackageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-players'],
        params: SteamPlayersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamPlayersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-reviews'],
        params: SteamReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-reviews-histogram'],
        params: SteamReviewsHistogramParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamReviewsHistogramResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-search'],
        params: SteamSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-search-results'],
        params: SteamSearchResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamSearchResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-steamspy'],
        params: SteamSteamspyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamSteamspyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-tags'],
        params: SteamTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-tags-list'],
        params: SteamTagsListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamTagsListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steam-top-sellers'],
        params: SteamTopSellersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamTopSellersResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-achievements'],
        params: SteamAchievementsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamAchievementsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-app'],
        params: SteamAppParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamAppResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-category'],
        params: SteamCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-charts-concurrent'],
        params: SteamChartsConcurrentParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamChartsConcurrentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-charts-most-played'],
        params: SteamChartsMostPlayedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamChartsMostPlayedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-charts-top-releases'],
        params: SteamChartsTopReleasesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamChartsTopReleasesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-community-recommendations'],
        params: SteamCommunityRecommendationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamCommunityRecommendationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-featured'],
        params: SteamFeaturedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamFeaturedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-featured-categories'],
        params: SteamFeaturedCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamFeaturedCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-guides'],
        params: SteamGuidesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-guides-author'],
        params: SteamGuidesAuthorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesAuthorResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-guides-author-discovery'],
        params: SteamGuidesAuthorDiscoveryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesAuthorDiscoveryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-guides-discovery'],
        params: SteamGuidesDiscoveryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesDiscoveryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-guides-featured'],
        params: SteamGuidesFeaturedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuidesFeaturedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-guide'],
        params: SteamGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-guide-comments'],
        params: SteamGuideCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamGuideCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-items'],
        params: SteamItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-news'],
        params: SteamNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-package'],
        params: SteamPackageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamPackageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-players'],
        params: SteamPlayersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamPlayersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-reviews'],
        params: SteamReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-reviews-histogram'],
        params: SteamReviewsHistogramParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamReviewsHistogramResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-search'],
        params: SteamSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-search-results'],
        params: SteamSearchResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamSearchResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-steamspy'],
        params: SteamSteamspyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamSteamspyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-tags'],
        params: SteamTagsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-tags-list'],
        params: SteamTagsListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamTagsListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steam-top-sellers'],
        params: SteamTopSellersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamTopSellersResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SteamClient(CrawloraClient):
    def __enter__(self) -> SteamClient: ...
    @overload
    def achievements(self, **params: Unpack[SteamAchievementsStreamParams]) -> BinaryIO: ...
    @overload
    def achievements(self, **params: Unpack[SteamAchievementsTextResponseParams]) -> str: ...
    @overload
    def achievements(self, **params: Unpack[SteamAchievementsDefaultParams]) -> SteamAchievementsResponse: ...
    @overload
    def app(self, **params: Unpack[SteamAppStreamParams]) -> BinaryIO: ...
    @overload
    def app(self, **params: Unpack[SteamAppTextResponseParams]) -> str: ...
    @overload
    def app(self, **params: Unpack[SteamAppDefaultParams]) -> SteamAppResponse: ...
    @overload
    def category(self, **params: Unpack[SteamCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[SteamCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[SteamCategoryDefaultParams]) -> SteamCategoryResponse: ...
    @overload
    def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentStreamParams]) -> BinaryIO: ...
    @overload
    def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentTextResponseParams]) -> str: ...
    @overload
    def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentDefaultParams]) -> SteamChartsConcurrentResponse: ...
    @overload
    def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedStreamParams]) -> BinaryIO: ...
    @overload
    def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedTextResponseParams]) -> str: ...
    @overload
    def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedDefaultParams]) -> SteamChartsMostPlayedResponse: ...
    @overload
    def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesStreamParams]) -> BinaryIO: ...
    @overload
    def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesTextResponseParams]) -> str: ...
    @overload
    def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesDefaultParams]) -> SteamChartsTopReleasesResponse: ...
    @overload
    def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsTextResponseParams]) -> str: ...
    @overload
    def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsDefaultParams]) -> SteamCommunityRecommendationsResponse: ...
    @overload
    def featured(self, **params: Unpack[SteamFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def featured(self, **params: Unpack[SteamFeaturedTextResponseParams]) -> str: ...
    @overload
    def featured(self, **params: Unpack[SteamFeaturedDefaultParams]) -> SteamFeaturedResponse: ...
    @overload
    def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesTextResponseParams]) -> str: ...
    @overload
    def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesDefaultParams]) -> SteamFeaturedCategoriesResponse: ...
    @overload
    def guides(self, **params: Unpack[SteamGuidesStreamParams]) -> BinaryIO: ...
    @overload
    def guides(self, **params: Unpack[SteamGuidesTextResponseParams]) -> str: ...
    @overload
    def guides(self, **params: Unpack[SteamGuidesDefaultParams]) -> SteamGuidesResponse: ...
    @overload
    def guides_author(self, **params: Unpack[SteamGuidesAuthorStreamParams]) -> BinaryIO: ...
    @overload
    def guides_author(self, **params: Unpack[SteamGuidesAuthorTextResponseParams]) -> str: ...
    @overload
    def guides_author(self, **params: Unpack[SteamGuidesAuthorDefaultParams]) -> SteamGuidesAuthorResponse: ...
    @overload
    def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryTextResponseParams]) -> str: ...
    @overload
    def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryDefaultParams]) -> SteamGuidesAuthorDiscoveryResponse: ...
    @overload
    def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryTextResponseParams]) -> str: ...
    @overload
    def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryDefaultParams]) -> SteamGuidesDiscoveryResponse: ...
    @overload
    def guides_featured(self, **params: Unpack[SteamGuidesFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def guides_featured(self, **params: Unpack[SteamGuidesFeaturedTextResponseParams]) -> str: ...
    @overload
    def guides_featured(self, **params: Unpack[SteamGuidesFeaturedDefaultParams]) -> SteamGuidesFeaturedResponse: ...
    @overload
    def guide(self, **params: Unpack[SteamGuideStreamParams]) -> BinaryIO: ...
    @overload
    def guide(self, **params: Unpack[SteamGuideTextResponseParams]) -> str: ...
    @overload
    def guide(self, **params: Unpack[SteamGuideDefaultParams]) -> SteamGuideResponse: ...
    @overload
    def guide_comments(self, **params: Unpack[SteamGuideCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def guide_comments(self, **params: Unpack[SteamGuideCommentsTextResponseParams]) -> str: ...
    @overload
    def guide_comments(self, **params: Unpack[SteamGuideCommentsDefaultParams]) -> SteamGuideCommentsResponse: ...
    @overload
    def items(self, **params: Unpack[SteamItemsStreamParams]) -> BinaryIO: ...
    @overload
    def items(self, **params: Unpack[SteamItemsTextResponseParams]) -> str: ...
    @overload
    def items(self, **params: Unpack[SteamItemsDefaultParams]) -> SteamItemsResponse: ...
    @overload
    def news(self, **params: Unpack[SteamNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[SteamNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[SteamNewsDefaultParams]) -> SteamNewsResponse: ...
    @overload
    def package(self, **params: Unpack[SteamPackageStreamParams]) -> BinaryIO: ...
    @overload
    def package(self, **params: Unpack[SteamPackageTextResponseParams]) -> str: ...
    @overload
    def package(self, **params: Unpack[SteamPackageDefaultParams]) -> SteamPackageResponse: ...
    @overload
    def players(self, **params: Unpack[SteamPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def players(self, **params: Unpack[SteamPlayersTextResponseParams]) -> str: ...
    @overload
    def players(self, **params: Unpack[SteamPlayersDefaultParams]) -> SteamPlayersResponse: ...
    @overload
    def reviews(self, **params: Unpack[SteamReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[SteamReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[SteamReviewsDefaultParams]) -> SteamReviewsResponse: ...
    @overload
    def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramStreamParams]) -> BinaryIO: ...
    @overload
    def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramTextResponseParams]) -> str: ...
    @overload
    def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramDefaultParams]) -> SteamReviewsHistogramResponse: ...
    @overload
    def search(self, **params: Unpack[SteamSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SteamSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SteamSearchDefaultParams]) -> SteamSearchResponse: ...
    @overload
    def search_results(self, **params: Unpack[SteamSearchResultsStreamParams]) -> BinaryIO: ...
    @overload
    def search_results(self, **params: Unpack[SteamSearchResultsTextResponseParams]) -> str: ...
    @overload
    def search_results(self, **params: Unpack[SteamSearchResultsDefaultParams]) -> SteamSearchResultsResponse: ...
    @overload
    def steamspy(self, **params: Unpack[SteamSteamspyStreamParams]) -> BinaryIO: ...
    @overload
    def steamspy(self, **params: Unpack[SteamSteamspyTextResponseParams]) -> str: ...
    @overload
    def steamspy(self, **params: Unpack[SteamSteamspyDefaultParams]) -> SteamSteamspyResponse: ...
    @overload
    def tags(self, **params: Unpack[SteamTagsStreamParams]) -> BinaryIO: ...
    @overload
    def tags(self, **params: Unpack[SteamTagsTextResponseParams]) -> str: ...
    @overload
    def tags(self, **params: Unpack[SteamTagsDefaultParams]) -> SteamTagsResponse: ...
    @overload
    def tags_list(self, **params: Unpack[SteamTagsListStreamParams]) -> BinaryIO: ...
    @overload
    def tags_list(self, **params: Unpack[SteamTagsListTextResponseParams]) -> str: ...
    @overload
    def tags_list(self, **params: Unpack[SteamTagsListDefaultParams]) -> SteamTagsListResponse: ...
    @overload
    def top_sellers(self, **params: Unpack[SteamTopSellersStreamParams]) -> BinaryIO: ...
    @overload
    def top_sellers(self, **params: Unpack[SteamTopSellersTextResponseParams]) -> str: ...
    @overload
    def top_sellers(self, **params: Unpack[SteamTopSellersDefaultParams]) -> SteamTopSellersResponse: ...

class AsyncSteamClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSteamClient: ...
    steam: _AsyncSteamGroup
    @overload
    async def achievements(self, **params: Unpack[SteamAchievementsStreamParams]) -> BinaryIO: ...
    @overload
    async def achievements(self, **params: Unpack[SteamAchievementsTextResponseParams]) -> str: ...
    @overload
    async def achievements(self, **params: Unpack[SteamAchievementsDefaultParams]) -> SteamAchievementsResponse: ...
    @overload
    async def app(self, **params: Unpack[SteamAppStreamParams]) -> BinaryIO: ...
    @overload
    async def app(self, **params: Unpack[SteamAppTextResponseParams]) -> str: ...
    @overload
    async def app(self, **params: Unpack[SteamAppDefaultParams]) -> SteamAppResponse: ...
    @overload
    async def category(self, **params: Unpack[SteamCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[SteamCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[SteamCategoryDefaultParams]) -> SteamCategoryResponse: ...
    @overload
    async def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentStreamParams]) -> BinaryIO: ...
    @overload
    async def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentTextResponseParams]) -> str: ...
    @overload
    async def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentDefaultParams]) -> SteamChartsConcurrentResponse: ...
    @overload
    async def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedStreamParams]) -> BinaryIO: ...
    @overload
    async def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedTextResponseParams]) -> str: ...
    @overload
    async def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedDefaultParams]) -> SteamChartsMostPlayedResponse: ...
    @overload
    async def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesStreamParams]) -> BinaryIO: ...
    @overload
    async def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesTextResponseParams]) -> str: ...
    @overload
    async def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesDefaultParams]) -> SteamChartsTopReleasesResponse: ...
    @overload
    async def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsDefaultParams]) -> SteamCommunityRecommendationsResponse: ...
    @overload
    async def featured(self, **params: Unpack[SteamFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def featured(self, **params: Unpack[SteamFeaturedTextResponseParams]) -> str: ...
    @overload
    async def featured(self, **params: Unpack[SteamFeaturedDefaultParams]) -> SteamFeaturedResponse: ...
    @overload
    async def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesTextResponseParams]) -> str: ...
    @overload
    async def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesDefaultParams]) -> SteamFeaturedCategoriesResponse: ...
    @overload
    async def guides(self, **params: Unpack[SteamGuidesStreamParams]) -> BinaryIO: ...
    @overload
    async def guides(self, **params: Unpack[SteamGuidesTextResponseParams]) -> str: ...
    @overload
    async def guides(self, **params: Unpack[SteamGuidesDefaultParams]) -> SteamGuidesResponse: ...
    @overload
    async def guides_author(self, **params: Unpack[SteamGuidesAuthorStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_author(self, **params: Unpack[SteamGuidesAuthorTextResponseParams]) -> str: ...
    @overload
    async def guides_author(self, **params: Unpack[SteamGuidesAuthorDefaultParams]) -> SteamGuidesAuthorResponse: ...
    @overload
    async def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryTextResponseParams]) -> str: ...
    @overload
    async def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryDefaultParams]) -> SteamGuidesAuthorDiscoveryResponse: ...
    @overload
    async def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryTextResponseParams]) -> str: ...
    @overload
    async def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryDefaultParams]) -> SteamGuidesDiscoveryResponse: ...
    @overload
    async def guides_featured(self, **params: Unpack[SteamGuidesFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_featured(self, **params: Unpack[SteamGuidesFeaturedTextResponseParams]) -> str: ...
    @overload
    async def guides_featured(self, **params: Unpack[SteamGuidesFeaturedDefaultParams]) -> SteamGuidesFeaturedResponse: ...
    @overload
    async def guide(self, **params: Unpack[SteamGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def guide(self, **params: Unpack[SteamGuideTextResponseParams]) -> str: ...
    @overload
    async def guide(self, **params: Unpack[SteamGuideDefaultParams]) -> SteamGuideResponse: ...
    @overload
    async def guide_comments(self, **params: Unpack[SteamGuideCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def guide_comments(self, **params: Unpack[SteamGuideCommentsTextResponseParams]) -> str: ...
    @overload
    async def guide_comments(self, **params: Unpack[SteamGuideCommentsDefaultParams]) -> SteamGuideCommentsResponse: ...
    @overload
    async def items(self, **params: Unpack[SteamItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def items(self, **params: Unpack[SteamItemsTextResponseParams]) -> str: ...
    @overload
    async def items(self, **params: Unpack[SteamItemsDefaultParams]) -> SteamItemsResponse: ...
    @overload
    async def news(self, **params: Unpack[SteamNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[SteamNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[SteamNewsDefaultParams]) -> SteamNewsResponse: ...
    @overload
    async def package(self, **params: Unpack[SteamPackageStreamParams]) -> BinaryIO: ...
    @overload
    async def package(self, **params: Unpack[SteamPackageTextResponseParams]) -> str: ...
    @overload
    async def package(self, **params: Unpack[SteamPackageDefaultParams]) -> SteamPackageResponse: ...
    @overload
    async def players(self, **params: Unpack[SteamPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def players(self, **params: Unpack[SteamPlayersTextResponseParams]) -> str: ...
    @overload
    async def players(self, **params: Unpack[SteamPlayersDefaultParams]) -> SteamPlayersResponse: ...
    @overload
    async def reviews(self, **params: Unpack[SteamReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[SteamReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[SteamReviewsDefaultParams]) -> SteamReviewsResponse: ...
    @overload
    async def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramTextResponseParams]) -> str: ...
    @overload
    async def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramDefaultParams]) -> SteamReviewsHistogramResponse: ...
    @overload
    async def search(self, **params: Unpack[SteamSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SteamSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SteamSearchDefaultParams]) -> SteamSearchResponse: ...
    @overload
    async def search_results(self, **params: Unpack[SteamSearchResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_results(self, **params: Unpack[SteamSearchResultsTextResponseParams]) -> str: ...
    @overload
    async def search_results(self, **params: Unpack[SteamSearchResultsDefaultParams]) -> SteamSearchResultsResponse: ...
    @overload
    async def steamspy(self, **params: Unpack[SteamSteamspyStreamParams]) -> BinaryIO: ...
    @overload
    async def steamspy(self, **params: Unpack[SteamSteamspyTextResponseParams]) -> str: ...
    @overload
    async def steamspy(self, **params: Unpack[SteamSteamspyDefaultParams]) -> SteamSteamspyResponse: ...
    @overload
    async def tags(self, **params: Unpack[SteamTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def tags(self, **params: Unpack[SteamTagsTextResponseParams]) -> str: ...
    @overload
    async def tags(self, **params: Unpack[SteamTagsDefaultParams]) -> SteamTagsResponse: ...
    @overload
    async def tags_list(self, **params: Unpack[SteamTagsListStreamParams]) -> BinaryIO: ...
    @overload
    async def tags_list(self, **params: Unpack[SteamTagsListTextResponseParams]) -> str: ...
    @overload
    async def tags_list(self, **params: Unpack[SteamTagsListDefaultParams]) -> SteamTagsListResponse: ...
    @overload
    async def top_sellers(self, **params: Unpack[SteamTopSellersStreamParams]) -> BinaryIO: ...
    @overload
    async def top_sellers(self, **params: Unpack[SteamTopSellersTextResponseParams]) -> str: ...
    @overload
    async def top_sellers(self, **params: Unpack[SteamTopSellersDefaultParams]) -> SteamTopSellersResponse: ...

class _AsyncSteamGroup:
    @overload
    async def achievements(self, **params: Unpack[SteamAchievementsStreamParams]) -> BinaryIO: ...
    @overload
    async def achievements(self, **params: Unpack[SteamAchievementsTextResponseParams]) -> str: ...
    @overload
    async def achievements(self, **params: Unpack[SteamAchievementsDefaultParams]) -> SteamAchievementsResponse: ...
    @overload
    async def app(self, **params: Unpack[SteamAppStreamParams]) -> BinaryIO: ...
    @overload
    async def app(self, **params: Unpack[SteamAppTextResponseParams]) -> str: ...
    @overload
    async def app(self, **params: Unpack[SteamAppDefaultParams]) -> SteamAppResponse: ...
    @overload
    async def category(self, **params: Unpack[SteamCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[SteamCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[SteamCategoryDefaultParams]) -> SteamCategoryResponse: ...
    @overload
    async def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentStreamParams]) -> BinaryIO: ...
    @overload
    async def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentTextResponseParams]) -> str: ...
    @overload
    async def charts_concurrent(self, **params: Unpack[SteamChartsConcurrentDefaultParams]) -> SteamChartsConcurrentResponse: ...
    @overload
    async def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedStreamParams]) -> BinaryIO: ...
    @overload
    async def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedTextResponseParams]) -> str: ...
    @overload
    async def charts_most_played(self, **params: Unpack[SteamChartsMostPlayedDefaultParams]) -> SteamChartsMostPlayedResponse: ...
    @overload
    async def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesStreamParams]) -> BinaryIO: ...
    @overload
    async def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesTextResponseParams]) -> str: ...
    @overload
    async def charts_top_releases(self, **params: Unpack[SteamChartsTopReleasesDefaultParams]) -> SteamChartsTopReleasesResponse: ...
    @overload
    async def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def community_recommendations(self, **params: Unpack[SteamCommunityRecommendationsDefaultParams]) -> SteamCommunityRecommendationsResponse: ...
    @overload
    async def featured(self, **params: Unpack[SteamFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def featured(self, **params: Unpack[SteamFeaturedTextResponseParams]) -> str: ...
    @overload
    async def featured(self, **params: Unpack[SteamFeaturedDefaultParams]) -> SteamFeaturedResponse: ...
    @overload
    async def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesTextResponseParams]) -> str: ...
    @overload
    async def featured_categories(self, **params: Unpack[SteamFeaturedCategoriesDefaultParams]) -> SteamFeaturedCategoriesResponse: ...
    @overload
    async def guides(self, **params: Unpack[SteamGuidesStreamParams]) -> BinaryIO: ...
    @overload
    async def guides(self, **params: Unpack[SteamGuidesTextResponseParams]) -> str: ...
    @overload
    async def guides(self, **params: Unpack[SteamGuidesDefaultParams]) -> SteamGuidesResponse: ...
    @overload
    async def guides_author(self, **params: Unpack[SteamGuidesAuthorStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_author(self, **params: Unpack[SteamGuidesAuthorTextResponseParams]) -> str: ...
    @overload
    async def guides_author(self, **params: Unpack[SteamGuidesAuthorDefaultParams]) -> SteamGuidesAuthorResponse: ...
    @overload
    async def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryTextResponseParams]) -> str: ...
    @overload
    async def guides_author_discovery(self, **params: Unpack[SteamGuidesAuthorDiscoveryDefaultParams]) -> SteamGuidesAuthorDiscoveryResponse: ...
    @overload
    async def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryTextResponseParams]) -> str: ...
    @overload
    async def guides_discovery(self, **params: Unpack[SteamGuidesDiscoveryDefaultParams]) -> SteamGuidesDiscoveryResponse: ...
    @overload
    async def guides_featured(self, **params: Unpack[SteamGuidesFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_featured(self, **params: Unpack[SteamGuidesFeaturedTextResponseParams]) -> str: ...
    @overload
    async def guides_featured(self, **params: Unpack[SteamGuidesFeaturedDefaultParams]) -> SteamGuidesFeaturedResponse: ...
    @overload
    async def guide(self, **params: Unpack[SteamGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def guide(self, **params: Unpack[SteamGuideTextResponseParams]) -> str: ...
    @overload
    async def guide(self, **params: Unpack[SteamGuideDefaultParams]) -> SteamGuideResponse: ...
    @overload
    async def guide_comments(self, **params: Unpack[SteamGuideCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def guide_comments(self, **params: Unpack[SteamGuideCommentsTextResponseParams]) -> str: ...
    @overload
    async def guide_comments(self, **params: Unpack[SteamGuideCommentsDefaultParams]) -> SteamGuideCommentsResponse: ...
    @overload
    async def items(self, **params: Unpack[SteamItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def items(self, **params: Unpack[SteamItemsTextResponseParams]) -> str: ...
    @overload
    async def items(self, **params: Unpack[SteamItemsDefaultParams]) -> SteamItemsResponse: ...
    @overload
    async def news(self, **params: Unpack[SteamNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[SteamNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[SteamNewsDefaultParams]) -> SteamNewsResponse: ...
    @overload
    async def package(self, **params: Unpack[SteamPackageStreamParams]) -> BinaryIO: ...
    @overload
    async def package(self, **params: Unpack[SteamPackageTextResponseParams]) -> str: ...
    @overload
    async def package(self, **params: Unpack[SteamPackageDefaultParams]) -> SteamPackageResponse: ...
    @overload
    async def players(self, **params: Unpack[SteamPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def players(self, **params: Unpack[SteamPlayersTextResponseParams]) -> str: ...
    @overload
    async def players(self, **params: Unpack[SteamPlayersDefaultParams]) -> SteamPlayersResponse: ...
    @overload
    async def reviews(self, **params: Unpack[SteamReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[SteamReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[SteamReviewsDefaultParams]) -> SteamReviewsResponse: ...
    @overload
    async def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramTextResponseParams]) -> str: ...
    @overload
    async def reviews_histogram(self, **params: Unpack[SteamReviewsHistogramDefaultParams]) -> SteamReviewsHistogramResponse: ...
    @overload
    async def search(self, **params: Unpack[SteamSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SteamSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SteamSearchDefaultParams]) -> SteamSearchResponse: ...
    @overload
    async def search_results(self, **params: Unpack[SteamSearchResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_results(self, **params: Unpack[SteamSearchResultsTextResponseParams]) -> str: ...
    @overload
    async def search_results(self, **params: Unpack[SteamSearchResultsDefaultParams]) -> SteamSearchResultsResponse: ...
    @overload
    async def steamspy(self, **params: Unpack[SteamSteamspyStreamParams]) -> BinaryIO: ...
    @overload
    async def steamspy(self, **params: Unpack[SteamSteamspyTextResponseParams]) -> str: ...
    @overload
    async def steamspy(self, **params: Unpack[SteamSteamspyDefaultParams]) -> SteamSteamspyResponse: ...
    @overload
    async def tags(self, **params: Unpack[SteamTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def tags(self, **params: Unpack[SteamTagsTextResponseParams]) -> str: ...
    @overload
    async def tags(self, **params: Unpack[SteamTagsDefaultParams]) -> SteamTagsResponse: ...
    @overload
    async def tags_list(self, **params: Unpack[SteamTagsListStreamParams]) -> BinaryIO: ...
    @overload
    async def tags_list(self, **params: Unpack[SteamTagsListTextResponseParams]) -> str: ...
    @overload
    async def tags_list(self, **params: Unpack[SteamTagsListDefaultParams]) -> SteamTagsListResponse: ...
    @overload
    async def top_sellers(self, **params: Unpack[SteamTopSellersStreamParams]) -> BinaryIO: ...
    @overload
    async def top_sellers(self, **params: Unpack[SteamTopSellersTextResponseParams]) -> str: ...
    @overload
    async def top_sellers(self, **params: Unpack[SteamTopSellersDefaultParams]) -> SteamTopSellersResponse: ...

SteamAchievementsDefaultParams = TypedDict('SteamAchievementsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
}, total=False)

SteamAchievementsTextResponseParams = TypedDict('SteamAchievementsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
}, total=False)

SteamAchievementsStreamParams = TypedDict('SteamAchievementsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
}, total=False)

SteamAppDefaultParams = TypedDict('SteamAppDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filters': NotRequired[str],
}, total=False)

SteamAppTextResponseParams = TypedDict('SteamAppTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filters': NotRequired[str],
}, total=False)

SteamAppStreamParams = TypedDict('SteamAppStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filters': NotRequired[str],
}, total=False)

SteamCategoryDefaultParams = TypedDict('SteamCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'free': NotRequired[bool],
    'released_only': NotRequired[bool],
    'coming_soon_only': NotRequired[bool],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamCategoryTextResponseParams = TypedDict('SteamCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'free': NotRequired[bool],
    'released_only': NotRequired[bool],
    'coming_soon_only': NotRequired[bool],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamCategoryStreamParams = TypedDict('SteamCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'free': NotRequired[bool],
    'released_only': NotRequired[bool],
    'coming_soon_only': NotRequired[bool],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsConcurrentDefaultParams = TypedDict('SteamChartsConcurrentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'enrich': NotRequired[bool],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsConcurrentTextResponseParams = TypedDict('SteamChartsConcurrentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'enrich': NotRequired[bool],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsConcurrentStreamParams = TypedDict('SteamChartsConcurrentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'enrich': NotRequired[bool],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsMostPlayedDefaultParams = TypedDict('SteamChartsMostPlayedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'enrich': NotRequired[bool],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsMostPlayedTextResponseParams = TypedDict('SteamChartsMostPlayedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'enrich': NotRequired[bool],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsMostPlayedStreamParams = TypedDict('SteamChartsMostPlayedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'enrich': NotRequired[bool],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamChartsTopReleasesDefaultParams = TypedDict('SteamChartsTopReleasesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SteamChartsTopReleasesTextResponseParams = TypedDict('SteamChartsTopReleasesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SteamChartsTopReleasesStreamParams = TypedDict('SteamChartsTopReleasesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SteamCommunityRecommendationsDefaultParams = TypedDict('SteamCommunityRecommendationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'review_filter': NotRequired[Literal['helpful', 'recent', 'funny']],
    'playtime_min': NotRequired[int],
    'playtime_max': NotRequired[int],
    'review_language': NotRequired[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamCommunityRecommendationsTextResponseParams = TypedDict('SteamCommunityRecommendationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'review_filter': NotRequired[Literal['helpful', 'recent', 'funny']],
    'playtime_min': NotRequired[int],
    'playtime_max': NotRequired[int],
    'review_language': NotRequired[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamCommunityRecommendationsStreamParams = TypedDict('SteamCommunityRecommendationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'review_filter': NotRequired[Literal['helpful', 'recent', 'funny']],
    'playtime_min': NotRequired[int],
    'playtime_max': NotRequired[int],
    'review_language': NotRequired[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamFeaturedDefaultParams = TypedDict('SteamFeaturedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamFeaturedTextResponseParams = TypedDict('SteamFeaturedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamFeaturedStreamParams = TypedDict('SteamFeaturedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamFeaturedCategoriesDefaultParams = TypedDict('SteamFeaturedCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamFeaturedCategoriesTextResponseParams = TypedDict('SteamFeaturedCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamFeaturedCategoriesStreamParams = TypedDict('SteamFeaturedCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamGuidesDefaultParams = TypedDict('SteamGuidesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
    'term': NotRequired[str],
    'sort': NotRequired[Literal['home', 'trend', 'toprated', 'mostrecent']],
    'language': NotRequired[Literal['Bulgarian', 'schinese', 'tchinese', 'Czech', 'Danish', 'Dutch', 'English', 'Finnish', 'French', 'German', 'Greek', 'Hungarian', 'Italian', 'Japanese', 'Korean', 'Norwegian', 'Polish', 'Portuguese', 'brazilian', 'Romanian', 'Russian', 'Spanish', 'Swedish', 'Thai', 'Turkish', 'Ukrainian', 'latam', 'vietnamese']],
    'locale': NotRequired[Literal['schinese', 'tchinese', 'japanese', 'koreana', 'thai', 'indonesian', 'malay', 'bulgarian', 'czech', 'danish', 'german', 'spanish', 'latam', 'greek', 'french', 'italian', 'hungarian', 'dutch', 'norwegian', 'polish', 'portuguese', 'brazilian', 'romanian', 'russian', 'finnish', 'swedish', 'turkish', 'vietnamese', 'ukrainian']],
    'category': NotRequired[list[Literal['Achievements', 'Characters', 'Classes', 'Co-op', 'Crafting', 'Game Modes', 'Gameplay Basics', 'Loot', 'Maps or Levels', 'Modding or Configuration', 'Multiplayer', 'Secrets', 'Story or Lore', 'Trading', 'Walkthroughs', 'Weapons', 'Workshop']]],
    'tag': NotRequired[list[str]],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[9, 18, 30]],
}, total=False)

SteamGuidesTextResponseParams = TypedDict('SteamGuidesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
    'term': NotRequired[str],
    'sort': NotRequired[Literal['home', 'trend', 'toprated', 'mostrecent']],
    'language': NotRequired[Literal['Bulgarian', 'schinese', 'tchinese', 'Czech', 'Danish', 'Dutch', 'English', 'Finnish', 'French', 'German', 'Greek', 'Hungarian', 'Italian', 'Japanese', 'Korean', 'Norwegian', 'Polish', 'Portuguese', 'brazilian', 'Romanian', 'Russian', 'Spanish', 'Swedish', 'Thai', 'Turkish', 'Ukrainian', 'latam', 'vietnamese']],
    'locale': NotRequired[Literal['schinese', 'tchinese', 'japanese', 'koreana', 'thai', 'indonesian', 'malay', 'bulgarian', 'czech', 'danish', 'german', 'spanish', 'latam', 'greek', 'french', 'italian', 'hungarian', 'dutch', 'norwegian', 'polish', 'portuguese', 'brazilian', 'romanian', 'russian', 'finnish', 'swedish', 'turkish', 'vietnamese', 'ukrainian']],
    'category': NotRequired[list[Literal['Achievements', 'Characters', 'Classes', 'Co-op', 'Crafting', 'Game Modes', 'Gameplay Basics', 'Loot', 'Maps or Levels', 'Modding or Configuration', 'Multiplayer', 'Secrets', 'Story or Lore', 'Trading', 'Walkthroughs', 'Weapons', 'Workshop']]],
    'tag': NotRequired[list[str]],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[9, 18, 30]],
}, total=False)

SteamGuidesStreamParams = TypedDict('SteamGuidesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
    'term': NotRequired[str],
    'sort': NotRequired[Literal['home', 'trend', 'toprated', 'mostrecent']],
    'language': NotRequired[Literal['Bulgarian', 'schinese', 'tchinese', 'Czech', 'Danish', 'Dutch', 'English', 'Finnish', 'French', 'German', 'Greek', 'Hungarian', 'Italian', 'Japanese', 'Korean', 'Norwegian', 'Polish', 'Portuguese', 'brazilian', 'Romanian', 'Russian', 'Spanish', 'Swedish', 'Thai', 'Turkish', 'Ukrainian', 'latam', 'vietnamese']],
    'locale': NotRequired[Literal['schinese', 'tchinese', 'japanese', 'koreana', 'thai', 'indonesian', 'malay', 'bulgarian', 'czech', 'danish', 'german', 'spanish', 'latam', 'greek', 'french', 'italian', 'hungarian', 'dutch', 'norwegian', 'polish', 'portuguese', 'brazilian', 'romanian', 'russian', 'finnish', 'swedish', 'turkish', 'vietnamese', 'ukrainian']],
    'category': NotRequired[list[Literal['Achievements', 'Characters', 'Classes', 'Co-op', 'Crafting', 'Game Modes', 'Gameplay Basics', 'Loot', 'Maps or Levels', 'Modding or Configuration', 'Multiplayer', 'Secrets', 'Story or Lore', 'Trading', 'Walkthroughs', 'Weapons', 'Workshop']]],
    'tag': NotRequired[list[str]],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[9, 18, 30]],
}, total=False)

SteamGuidesAuthorDefaultParams = TypedDict('SteamGuidesAuthorDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'profile': Required[str],
    'view': NotRequired[Literal['items', 'favorited']],
    'appid': NotRequired[str],
    'locale': NotRequired[Literal['schinese', 'tchinese', 'japanese', 'koreana', 'thai', 'indonesian', 'malay', 'bulgarian', 'czech', 'danish', 'german', 'spanish', 'latam', 'greek', 'french', 'italian', 'hungarian', 'dutch', 'norwegian', 'polish', 'portuguese', 'brazilian', 'romanian', 'russian', 'finnish', 'swedish', 'turkish', 'vietnamese', 'ukrainian']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[9, 18, 30]],
}, total=False)

SteamGuidesAuthorTextResponseParams = TypedDict('SteamGuidesAuthorTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'profile': Required[str],
    'view': NotRequired[Literal['items', 'favorited']],
    'appid': NotRequired[str],
    'locale': NotRequired[Literal['schinese', 'tchinese', 'japanese', 'koreana', 'thai', 'indonesian', 'malay', 'bulgarian', 'czech', 'danish', 'german', 'spanish', 'latam', 'greek', 'french', 'italian', 'hungarian', 'dutch', 'norwegian', 'polish', 'portuguese', 'brazilian', 'romanian', 'russian', 'finnish', 'swedish', 'turkish', 'vietnamese', 'ukrainian']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[9, 18, 30]],
}, total=False)

SteamGuidesAuthorStreamParams = TypedDict('SteamGuidesAuthorStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'profile': Required[str],
    'view': NotRequired[Literal['items', 'favorited']],
    'appid': NotRequired[str],
    'locale': NotRequired[Literal['schinese', 'tchinese', 'japanese', 'koreana', 'thai', 'indonesian', 'malay', 'bulgarian', 'czech', 'danish', 'german', 'spanish', 'latam', 'greek', 'french', 'italian', 'hungarian', 'dutch', 'norwegian', 'polish', 'portuguese', 'brazilian', 'romanian', 'russian', 'finnish', 'swedish', 'turkish', 'vietnamese', 'ukrainian']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[9, 18, 30]],
}, total=False)

SteamGuidesAuthorDiscoveryDefaultParams = TypedDict('SteamGuidesAuthorDiscoveryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'profile': Required[str],
}, total=False)

SteamGuidesAuthorDiscoveryTextResponseParams = TypedDict('SteamGuidesAuthorDiscoveryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'profile': Required[str],
}, total=False)

SteamGuidesAuthorDiscoveryStreamParams = TypedDict('SteamGuidesAuthorDiscoveryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'profile': Required[str],
}, total=False)

SteamGuidesDiscoveryDefaultParams = TypedDict('SteamGuidesDiscoveryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
}, total=False)

SteamGuidesDiscoveryTextResponseParams = TypedDict('SteamGuidesDiscoveryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
}, total=False)

SteamGuidesDiscoveryStreamParams = TypedDict('SteamGuidesDiscoveryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
}, total=False)

SteamGuidesFeaturedDefaultParams = TypedDict('SteamGuidesFeaturedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SteamGuidesFeaturedTextResponseParams = TypedDict('SteamGuidesFeaturedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SteamGuidesFeaturedStreamParams = TypedDict('SteamGuidesFeaturedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SteamGuideDefaultParams = TypedDict('SteamGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

SteamGuideTextResponseParams = TypedDict('SteamGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

SteamGuideStreamParams = TypedDict('SteamGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

SteamGuideCommentsDefaultParams = TypedDict('SteamGuideCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'owner_id': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

SteamGuideCommentsTextResponseParams = TypedDict('SteamGuideCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'owner_id': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

SteamGuideCommentsStreamParams = TypedDict('SteamGuideCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'owner_id': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
}, total=False)

SteamItemsDefaultParams = TypedDict('SteamItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appids': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'include': NotRequired[str],
}, total=False)

SteamItemsTextResponseParams = TypedDict('SteamItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appids': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'include': NotRequired[str],
}, total=False)

SteamItemsStreamParams = TypedDict('SteamItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appids': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'include': NotRequired[str],
}, total=False)

SteamNewsDefaultParams = TypedDict('SteamNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
    'count': NotRequired[int],
    'maxlength': NotRequired[int],
}, total=False)

SteamNewsTextResponseParams = TypedDict('SteamNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
    'count': NotRequired[int],
    'maxlength': NotRequired[int],
}, total=False)

SteamNewsStreamParams = TypedDict('SteamNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
    'count': NotRequired[int],
    'maxlength': NotRequired[int],
}, total=False)

SteamPackageDefaultParams = TypedDict('SteamPackageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'packageid': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamPackageTextResponseParams = TypedDict('SteamPackageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'packageid': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamPackageStreamParams = TypedDict('SteamPackageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'packageid': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamPlayersDefaultParams = TypedDict('SteamPlayersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
}, total=False)

SteamPlayersTextResponseParams = TypedDict('SteamPlayersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
}, total=False)

SteamPlayersStreamParams = TypedDict('SteamPlayersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
}, total=False)

SteamReviewsDefaultParams = TypedDict('SteamReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
    'filter': NotRequired[Literal['recent', 'updated', 'all']],
    'language': NotRequired[str],
    'review_type': NotRequired[Literal['all', 'positive', 'negative']],
    'purchase_type': NotRequired[Literal['all', 'steam', 'non_steam_purchase']],
    'day_range': NotRequired[int],
    'num_per_page': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

SteamReviewsTextResponseParams = TypedDict('SteamReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
    'filter': NotRequired[Literal['recent', 'updated', 'all']],
    'language': NotRequired[str],
    'review_type': NotRequired[Literal['all', 'positive', 'negative']],
    'purchase_type': NotRequired[Literal['all', 'steam', 'non_steam_purchase']],
    'day_range': NotRequired[int],
    'num_per_page': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

SteamReviewsStreamParams = TypedDict('SteamReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
    'filter': NotRequired[Literal['recent', 'updated', 'all']],
    'language': NotRequired[str],
    'review_type': NotRequired[Literal['all', 'positive', 'negative']],
    'purchase_type': NotRequired[Literal['all', 'steam', 'non_steam_purchase']],
    'day_range': NotRequired[int],
    'num_per_page': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

SteamReviewsHistogramDefaultParams = TypedDict('SteamReviewsHistogramDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
    'language': NotRequired[str],
}, total=False)

SteamReviewsHistogramTextResponseParams = TypedDict('SteamReviewsHistogramTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
    'language': NotRequired[str],
}, total=False)

SteamReviewsHistogramStreamParams = TypedDict('SteamReviewsHistogramStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
    'language': NotRequired[str],
}, total=False)

SteamSearchDefaultParams = TypedDict('SteamSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamSearchTextResponseParams = TypedDict('SteamSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamSearchStreamParams = TypedDict('SteamSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamSearchResultsDefaultParams = TypedDict('SteamSearchResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'sort_by': NotRequired[Literal['Relevance', 'Released_DESC', 'Name_ASC', 'Price_ASC', 'Price_DESC', 'Reviews_DESC']],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamSearchResultsTextResponseParams = TypedDict('SteamSearchResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'sort_by': NotRequired[Literal['Relevance', 'Released_DESC', 'Name_ASC', 'Price_ASC', 'Price_DESC', 'Reviews_DESC']],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamSearchResultsStreamParams = TypedDict('SteamSearchResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'sort_by': NotRequired[Literal['Relevance', 'Released_DESC', 'Name_ASC', 'Price_ASC', 'Price_DESC', 'Reviews_DESC']],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamSteamspyDefaultParams = TypedDict('SteamSteamspyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
}, total=False)

SteamSteamspyTextResponseParams = TypedDict('SteamSteamspyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
}, total=False)

SteamSteamspyStreamParams = TypedDict('SteamSteamspyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
}, total=False)

SteamTagsDefaultParams = TypedDict('SteamTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tags': NotRequired[str],
    'untags': NotRequired[str],
    'category1': NotRequired[str],
    'category2': NotRequired[str],
    'category3': NotRequired[str],
    'os': NotRequired[str],
    'maxprice': NotRequired[str],
    'specials': NotRequired[bool],
    'hidef2p': NotRequired[bool],
    'deck_compatibility': NotRequired[Literal['1', '2', '3']],
    'vrsupport': NotRequired[str],
    'filter': NotRequired[Literal['globaltopsellers', 'topsellers', 'popularnew', 'comingsoon']],
    'supportedlang': NotRequired[str],
    'sort_by': NotRequired[Literal['Relevance', 'Released_DESC', 'Name_ASC', 'Price_ASC', 'Price_DESC', 'Reviews_DESC']],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamTagsTextResponseParams = TypedDict('SteamTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tags': NotRequired[str],
    'untags': NotRequired[str],
    'category1': NotRequired[str],
    'category2': NotRequired[str],
    'category3': NotRequired[str],
    'os': NotRequired[str],
    'maxprice': NotRequired[str],
    'specials': NotRequired[bool],
    'hidef2p': NotRequired[bool],
    'deck_compatibility': NotRequired[Literal['1', '2', '3']],
    'vrsupport': NotRequired[str],
    'filter': NotRequired[Literal['globaltopsellers', 'topsellers', 'popularnew', 'comingsoon']],
    'supportedlang': NotRequired[str],
    'sort_by': NotRequired[Literal['Relevance', 'Released_DESC', 'Name_ASC', 'Price_ASC', 'Price_DESC', 'Reviews_DESC']],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamTagsStreamParams = TypedDict('SteamTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tags': NotRequired[str],
    'untags': NotRequired[str],
    'category1': NotRequired[str],
    'category2': NotRequired[str],
    'category3': NotRequired[str],
    'os': NotRequired[str],
    'maxprice': NotRequired[str],
    'specials': NotRequired[bool],
    'hidef2p': NotRequired[bool],
    'deck_compatibility': NotRequired[Literal['1', '2', '3']],
    'vrsupport': NotRequired[str],
    'filter': NotRequired[Literal['globaltopsellers', 'topsellers', 'popularnew', 'comingsoon']],
    'supportedlang': NotRequired[str],
    'sort_by': NotRequired[Literal['Relevance', 'Released_DESC', 'Name_ASC', 'Price_ASC', 'Price_DESC', 'Reviews_DESC']],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

SteamTagsListDefaultParams = TypedDict('SteamTagsListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'l': NotRequired[str],
}, total=False)

SteamTagsListTextResponseParams = TypedDict('SteamTagsListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'l': NotRequired[str],
}, total=False)

SteamTagsListStreamParams = TypedDict('SteamTagsListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'l': NotRequired[str],
}, total=False)

SteamTopSellersDefaultParams = TypedDict('SteamTopSellersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'start_date': NotRequired[int],
}, total=False)

SteamTopSellersTextResponseParams = TypedDict('SteamTopSellersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'start_date': NotRequired[int],
}, total=False)

SteamTopSellersStreamParams = TypedDict('SteamTopSellersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'start': NotRequired[int],
    'count': NotRequired[int],
    'start_date': NotRequired[int],
}, total=False)
