from fastapi import APIRouter, Query

from models.canonical import make_envelope
from services import canonical_mapper
from services.client import fetch_dsa_progress, fetch_subjects_progress, gather_primary
from services.stats_svg import parse_exclude_list, stats_svg_response


router = APIRouter(tags=["Canonical"])


@router.get("/{username}/stats/svg", summary="Stats SVG card")
async def get_stats_svg(
    username: str,
    theme: str = Query("dark", description="Card theme: dark or light"),
    exclude: str | None = Query(
        None,
        description="Comma-separated topics to exclude from the topic bars",
    ),
):
    progress_payload, subjects_payload = await gather_primary(
        fetch_dsa_progress(username), fetch_subjects_progress(username)
    )
    data = canonical_mapper.stats_from(progress_payload, subjects_payload)
    return stats_svg_response(
        "tuf",
        username,
        data,
        theme=theme,
        exclude=parse_exclude_list(exclude),
    )


@router.get("/{username}/stats")
async def get_stats(username: str):
    progress_payload, subjects_payload = await gather_primary(
        fetch_dsa_progress(username), fetch_subjects_progress(username)
    )
    return make_envelope(
        username,
        canonical_mapper.stats_from(progress_payload, subjects_payload),
        legacy=progress_payload,
    )
