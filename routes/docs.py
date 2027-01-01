"""Docs page settings for the takeUforward service.

Only values that differ per service belong here. Rendering and routes live in
``routes/docs_shared.py``, which is byte-identical in every stats API repository.
"""

from core.cache_control import BROWSER_MAX_AGE_SECONDS, CDN_MAX_AGE_SECONDS
from core.config import cache_rate_limit_settings as limits
from routes.docs_shared import (
    Endpoint,
    Limits,
    Site,
    build_docs_router,
    heatmap_params,
    svg_params,
)
from services.stats_svg import SVG_CACHE_SECONDS

# Dark disc, italic "TUF" wordmark and orange chevron.
_BADGE = (
    '<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"'
    ' style="width:24px;height:24px">'
    '<rect width="24" height="24" rx="6" fill="#0a0a0c"/>'
    '<text x="10.4" y="15.7" font-family="Arial, Helvetica, sans-serif" font-size="8.6"'
    ' font-weight="900" font-style="italic" letter-spacing="-0.6" text-anchor="middle"'
    ' fill="#fafafa">TUF</text>'
    '<path d="M17.3 10.9 19.7 13 17.3 15.1" fill="none" stroke="#ff7a3d" stroke-width="1.5"'
    ' stroke-linecap="round" stroke-linejoin="round"/></svg>'
)
_FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<circle cx="32" cy="32" r="32" fill="#0a0a0c"/>'
    '<text x="27" y="41" font-family="Arial, Helvetica, sans-serif" font-size="23"'
    ' font-weight="900" font-style="italic" letter-spacing="-1.5" text-anchor="middle"'
    ' fill="#fafafa">TUF</text>'
    '<path d="M45 27 53 34 45 41" fill="none" stroke="#ff7a3d" stroke-width="5"'
    ' stroke-linecap="round" stroke-linejoin="round"/></svg>'
)

# Real responses from 26 December 2026, with long lists cut short.
EXAMPLES = {
    "/{username}": {
        "status": "success",
        "message": "retrieved",
        "platform": "tuf",
        "username": "demo",
        "cached": False,
        "data": {
            "totalSolved": 70,
            "totalActiveDays": 1,
            "totalContests": 0,
            "currentRating": None,
            "maxRating": None,
            "rank": None,
            "badgesCount": 0,
        },
    },
    "/{username}/profile": {
        "status": "success",
        "message": "Profile details fetched successfully",
        "platform": "tuf",
        "username": "demo",
        "cached": False,
        "data": {
            "displayName": "Demo Guy",
            "username": "demo",
            "avatar": None,
            "country": None,
            "countryFlag": None,
            "institution": None,
            "company": None,
            "bio": None,
            "websites": [],
            "social": {"github": None, "twitter": None, "linkedin": None},
            "verified": False,
        },
    },
    "/{username}/stats": {
        "status": "success",
        "message": "DSA progress fetched",
        "platform": "tuf",
        "username": "demo",
        "cached": False,
        "data": {
            "totalSolved": 70,
            "totalQuestions": 1518,
            "acceptanceRate": None,
            "byDifficulty": {"easy": 0, "medium": 0, "hard": 0},
            "topicAnalysis": [],
        },
    },
    "/{username}/heatmap": {
        "status": "success",
        "message": "retrieved",
        "platform": "tuf",
        "username": "demo",
        "cached": False,
        "data": {
            "totalSubmissions": 1,
            "totalActiveDays": 1,
            "currentStreak": 0,
            "longestStreak": 1,
            "maxDailySubmissions": 1,
            "firstActiveDate": "2026-10-06",
            "lastActiveDate": "2026-10-06",
            "dailyContributions": [{"date": "2026-10-06", "count": 1, "level": 4}],
            "yearlyContributions": [{"year": 2026, "totalSubmissions": 1, "activeDays": 1}],
            "availableYears": [2026],
            "view": "all",
            "year": None,
            "startDate": "2026-10-06",
            "endDate": "2026-10-06",
        },
    },
    "/{username}/contests": {
        "status": "success",
        "message": "retrieved",
        "platform": "tuf",
        "username": "demo",
        "cached": False,
        "data": {
            "count": 0,
            "rating": None,
            "maxRating": None,
            "rank": None,
            "globalRanking": None,
            "topPercentage": None,
            "history": [],
        },
    },
    "/{username}/rating": {
        "status": "success",
        "message": "retrieved",
        "platform": "tuf",
        "username": "demo",
        "cached": False,
        "data": {"current": None, "max": None, "history": []},
    },
    "/{username}/badges": {
        "status": "success",
        "message": "retrieved",
        "platform": "tuf",
        "username": "demo",
        "cached": False,
        "data": {"count": 0, "active": None, "list": []},
    },
}

SITE = Site(
    key="tuf",
    name="takeUforward",
    accent="#ff7a3d",
    origin="https://tuf-stats.tashif.codes",
    repo="tashifkhan/TUF-Stats-API",
    param="username",
    handle="username",
    sample="demo",
    title="takeUforward Stats API: DSA progress as JSON",
    description=(
        "Free REST API for public takeUforward (TUF) profiles. Get DSA problems solved and a daily "
        "activity heatmap as JSON, or an SVG stats card for a README."
    ),
    lede=(
        "Look up any public takeUforward (TUF) profile over REST. You get DSA problems solved, the "
        "size of the problem set and a daily activity heatmap."
    ),
    about=(
        "takeUforward has no documented public API, so this service calls the endpoints its own "
        "website uses and returns them in one format."
    ),
    quickstart="/{username}",
    platform_owner="takeUforward",
    card_shows="the total solved count and a bar for each difficulty",
    exclude_what="topics",
    examples_date="26 December 2026",
    limits=Limits(
        ip_requests=limits.rate_limit_ip_requests,
        handle_requests=limits.rate_limit_handle_requests,
        window_seconds=limits.rate_limit_window_seconds,
        unknown_ttl=limits.invalid_user_cache_ttl_seconds,
        unknown_ip_requests=limits.invalid_rate_limit_ip_requests,
        unknown_handle_requests=limits.invalid_rate_limit_handle_requests,
        unknown_window_seconds=limits.invalid_rate_limit_window_seconds,
        backoff_base=limits.rate_limit_backoff_base_seconds,
        backoff_max=limits.rate_limit_backoff_max_seconds,
        store_ttl=limits.cache_ttl_seconds,
        svg_store_ttl=SVG_CACHE_SECONDS,
        browser_ttl=BROWSER_MAX_AGE_SECONDS,
        cdn_ttl=CDN_MAX_AGE_SECONDS,
    ),
    legacy_fields=True,
    logo_html=_BADGE,
    favicon_svg=_FAVICON,
    endpoints=(
        Endpoint(
            "/{username}",
            "Summary",
            (
                "Solved count and active days in one response. Contest, rating and badge fields are "
                "empty for this platform."
            ),
            example=EXAMPLES["/{username}"],
        ),
        Endpoint(
            "/{username}/profile",
            "Profile",
            "Display name, avatar, institution and social links, when the user filled them in.",
            example=EXAMPLES["/{username}/profile"],
        ),
        Endpoint(
            "/{username}/stats",
            "DSA progress",
            (
                "Problems solved, the number of problems available, and counts by difficulty and "
                "subject when takeUforward returns them."
            ),
            example=EXAMPLES["/{username}/stats"],
        ),
        Endpoint(
            "/{username}/stats/svg",
            "SVG stats card",
            "The solved counts drawn as an image for a README.",
            query=svg_params("topics"),
        ),
        Endpoint(
            "/{username}/heatmap",
            "Activity heatmap",
            (
                "Submissions per day with a level from 0 to 4, streaks, active days and yearly "
                "totals."
            ),
            query=heatmap_params(),
            example=EXAMPLES["/{username}/heatmap"],
        ),
        Endpoint(
            "/{username}/contests",
            "Contests",
            (
                "Always empty for takeUforward. The path exists so one client can call the same "
                "routes on every platform."
            ),
            example=EXAMPLES["/{username}/contests"],
        ),
        Endpoint(
            "/{username}/rating",
            "Rating",
            (
                "Always empty for takeUforward. The path exists so one client can call the same "
                "routes on every platform."
            ),
            example=EXAMPLES["/{username}/rating"],
        ),
        Endpoint(
            "/{username}/badges",
            "Badges",
            (
                "Always empty for takeUforward. The path exists so one client can call the same "
                "routes on every platform."
            ),
            example=EXAMPLES["/{username}/badges"],
        ),
    ),
)

router = build_docs_router(SITE)
docs_router = router
